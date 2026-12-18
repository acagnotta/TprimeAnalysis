#!/usr/bin/env python3
# Expected MC events and selection efficiencies in the analysis regions, from the postSelector histograms.
#
# The postSelector histograms of a MC sample are normalized to sigma[pb]*1e3/ntot (1 fb^-1), so for every region:
#   yield      = integral * lumi[fb^-1]
#   efficiency = integral / (sigma[pb]*1e3)    (weighted, all the weights of the weightset included)
#   N_eff      = (integral/error)^2           (effective number of MC events, to judge the MC statistics)
# For a dataset with components the yields are summed and the efficiency is sum(integral) / sum(sigma*1e3).
#
# usage (from plotting/, standalone environment):
#   python3 yields.py --era 2024
#   python3 yields.py --era 2024 --folder <hist_folder>/<weightset>/plots/ --lumi 109.82 --datasets TTZ_2024,WZ_2024 --regions SR,SR_TorXT --components --csv yields.csv
import os
import sys
import csv
import ctypes
import optparse
import importlib.util
import ROOT
ROOT.gROOT.SetBatch()
ROOT.TH1.AddDirectory(False)
from PhysicsTools.NanoAODTools.postprocessing.samples.samples import sample_dict
from PhysicsTools.NanoAODTools.postprocessing.samples.samples_minorBkg_Run3 import samples_dict_minor_bkg_run3

here            = os.path.dirname(os.path.abspath(__file__))
# names of variables.py: <Sel>[_RE|MI|ME][_BL|BT][_L|T|XT|TorXT][_0F|1F][_MET200], b-tag Medium and MET>250 implicit
# (SR_BL, CR_AH_BL, ... with b-tag Loose); top: TorXT = Tight incl. XT (EventTopCategory 1-6), T = Tight not XT (4-6), XT (1-3), VR_L = Loose not Tight (7-9)
default_regions = ["SR", "SR_TorXT", "SR_T", "SR_XT", "VR_L", "CR_AH", "CR_SL", "CR_WJ", "CR_ZJ"]

usage   = "python3 yields.py --era 2024 [--folder <plots folder>] [--lumi <fb-1>] [--datasets A,B] [--regions SR,SR_TorXT | all] [--components] [--csv out.csv]"
parser  = optparse.OptionParser(usage)
parser.add_option("--era",        dest="era",        type=str,  default="2024",                    help="era: key of folder_dict, lumi_dict and datasets_to_plot in config.yaml")
parser.add_option("--folder",     dest="folder",     type=str,  default="",                        help="folder with the <sample>.root files of postSelector (default: folder_dict[era] + plots/ of config.yaml, as produce_stacks.py)")
parser.add_option("--lumi",       dest="lumi",       type=float, default=-1,                       help="luminosity in fb^-1 (default: lumi_dict[era] of config.yaml)")
parser.add_option("--datasets",   dest="datasets",   type=str,  default="",                        help="datasets separated by commas (default: the MC datasets of datasets_to_plot[era], plus the minor backgrounds for 2024)")
parser.add_option("--regions",    dest="regions",    type=str,  default=",".join(default_regions), help="regions separated by commas, or all (default: %default)")
parser.add_option("--var",        dest="var",        type=str,  default="PuppiMET_T1_pt_nominal",  help="variable whose histogram is integrated (default: %default)")
parser.add_option("--varfile",    dest="varfile",    type=str,  default=os.path.join(here, "../variables.py"), help="variables file (regions and variables), as for postSelector")
parser.add_option("--components", dest="components", action="store_true", default=False,          help="print also the components of every dataset")
parser.add_option("--csv",        dest="csv",        type=str,  default="",                        help="write the table (components included) in this csv file")
(opt, args) = parser.parse_args()

#### config.yaml (optional if --folder and --lumi are given)
config      = {}
config_path = os.path.join(here, "../config/config.yaml")
if os.path.exists(config_path):
    import yaml
    with open(config_path, "r") as _f:
        config = yaml.safe_load(_f) or {}
plotting    = config.get("plotting", {})
folder_era  = plotting.get("folder_dict", {}).get(opt.era, "")
folder      = opt.folder or (folder_era + "plots/" if folder_era else "")
lumi        = opt.lumi if opt.lumi > 0 else plotting.get("lumi_dict", {}).get(opt.era, -1)
if folder == "" or lumi <= 0:
    print(f"ERROR: give --folder and --lumi, or fill folder_dict and lumi_dict for {opt.era} in {config_path}")
    sys.exit(1)
if not folder.endswith("/"):
    folder += "/"

#### variables.py: regions and the flow treatment of the variable
spec        = importlib.util.spec_from_file_location("variables", os.path.abspath(opt.varfile))
variables   = importlib.util.module_from_spec(spec)
spec.loader.exec_module(variables)
var_obj     = [v for v in variables.vars if v._name == opt.var]
if not var_obj:
    print(f"ERROR: {opt.var} is not in {opt.varfile}")
    sys.exit(1)
# savehisto merges the under/overflow into the first/last bin (leaving them in the flow bins too) unless noUnOvFlowbin:
# integrate bins 1..n in that case, the flow bins included otherwise, so that every selected event is counted once
flow_merged = not var_obj[0]._noUnOvFlowbin
regions     = list(variables.regions.keys()) if opt.regions == "all" else [r for r in opt.regions.split(",") if r]
missing_reg = [r for r in regions if r not in variables.regions]
if missing_reg:
    print(f"WARNING: regions not in {opt.varfile}, skipped: {missing_reg}")
    regions = [r for r in regions if r in variables.regions]

#### datasets
if opt.datasets:
    datasets = opt.datasets.split(",")
else:
    datasets = [d for d in plotting.get("datasets_to_plot", {}).get(opt.era, []) if "Data" not in d]
    if opt.era == "2024":
        minor       = {k: v for k, v in samples_dict_minor_bkg_run3.items() if k.endswith("_" + opt.era)}
        components  = {c.label for v in minor.values() if hasattr(v, "components") for c in v.components}
        datasets   += [k for k in minor if k not in components and k not in datasets]
unknown = [d for d in datasets if d not in sample_dict]
if unknown:
    print(f"ERROR: datasets not in sample_dict: {unknown}")
    sys.exit(1)

def is_signal(label):
    return ("Tprime" in label) or ("tDM" in label)         # as in produce_stacks.py

def integral_and_error(h):
    first, last = (1, h.GetNbinsX()) if flow_merged else (0, h.GetNbinsX() + 1)
    err         = ctypes.c_double(0.)
    val         = h.IntegralAndError(first, last, err)
    return val, err.value

#### read the histograms: res[sample label][region] = (integral per fb^-1, error) or None if the file/histogram is missing
res          = {}
missing      = []
for d in datasets:
    for s in (sample_dict[d].components if hasattr(sample_dict[d], "components") else [sample_dict[d]]):
        res[s.label] = {}
        path         = folder + s.label + ".root"
        f            = ROOT.TFile.Open(path) if os.path.exists(path) else None
        if not f or f.IsZombie():
            missing.append(s.label)
            res[s.label] = {r: None for r in regions}
            continue
        for r in regions:
            h = f.Get(f"{opt.var}_{r}_nominal") or f.Get(f"{opt.var}_{r}")      # _nominal with --syst
            res[s.label][r] = integral_and_error(h) if h else None
        f.Close()
if missing:
    print(f"WARNING: no histograms for {len(missing)} samples (not processed yet?): {missing}")

def row(name, comps):
    # yields of a list of components in every region: {region: (sigma, yield, stat, N_eff, eff)} (None if nothing found)
    out = {}
    for r in regions:
        found = [(s, res[s.label][r]) for s in comps if res[s.label][r] is not None]
        if not found:
            out[r] = None
            continue
        integral = sum(v[0] for s, v in found)
        err2     = sum(v[1] ** 2 for s, v in found)
        sigma    = sum(s.sigma for s, v in found)
        out[r]   = (sigma, integral * lumi, err2 ** 0.5 * lumi, integral ** 2 / err2 if err2 > 0 else 0., integral / (sigma * 1e3))
    return out

table = []      # (kind, name, {region: values}) with kind in bkg, sig, comp
for d in datasets:
    comps = sample_dict[d].components if hasattr(sample_dict[d], "components") else [sample_dict[d]]
    table.append(("sig" if is_signal(d) else "bkg", d, row(d, comps)))
    if len(comps) > 1:
        for s in comps:
            table.append(("comp", s.label, row(s.label, [s])))

#### print
print(f"\nfolder: {folder}\nvariable: {opt.var}   lumi: {lumi} fb^-1   yield = expected events, stat = MC stat. error, N_eff = effective MC events, eff = weighted efficiency\n")
hdr = f"{'dataset':42s} {'sigma[pb]':>11s} {'yield':>11s} {'stat':>9s} {'N_eff':>9s} {'eff':>10s} {'frac bkg':>9s}"
for r in regions:
    tot_bkg = sum(v[r][1] for k, n, v in table if k == "bkg" and v[r] is not None)
    print(f"=== {r}: {variables.regions[r]}")
    print(hdr)
    for kind, name, vals in table:
        if kind == "comp" and not opt.components:
            continue
        v      = vals[r]
        indent = "  " if kind == "comp" else ""
        if v is None:
            print(f"{(indent + name):42s} {'-':>11s}")
            continue
        frac   = f"{v[1] / tot_bkg:9.3f}" if (kind == "bkg" and tot_bkg > 0) else " " * 9
        print(f"{(indent + name):42s} {v[0]:11.4g} {v[1]:11.2f} {v[2]:9.2f} {v[3]:9.0f} {v[4]:10.3e} {frac}")
    print(f"{'total background':42s} {'':11s} {tot_bkg:11.2f}\n")

if opt.csv:
    with open(opt.csv, "w", newline="") as fcsv:
        w = csv.writer(fcsv)
        w.writerow(["region", "kind", "dataset", "sigma_pb", "yield", "stat", "N_eff", "eff"])
        for r in regions:
            for kind, name, vals in table:
                if vals[r] is not None:
                    w.writerow([r, kind, name] + [f"{x:.6g}" for x in vals[r]])
    print(f"csv written: {opt.csv}")
