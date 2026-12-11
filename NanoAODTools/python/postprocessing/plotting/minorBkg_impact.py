#!/usr/bin/env python3
# Impact of the minor backgrounds on the background yields: relative variation of the total background
# Delta = sum(minor) / sum(main) when the minor backgrounds are added to the main ones, per region and per bin.
#
# The postSelector histograms of a MC sample are normalized to 1 fb^-1 (sigma*1e3/sum of the generator weights):
# yields = integral * lumi. The main and the minor backgrounds can be in different folders (e.g. produced by
# different people): --main_folder and --minor_folder. If the main histograms use other region names (e.g. the
# names before the renaming of variables.py), --main_regions gives them, in the same order as --regions.
#
# Outputs in --outdir:
#   summary_<var>.png/.pdf               Delta per region, stacked by group of minor backgrounds, total on top of each bar
#   <var>_<region>.png/.pdf              Delta per bin of <var> in <region> (MT_T: binning of the statistical analysis)
#   minorBkg_impact_<var>.csv            yields per region (every dataset, main and minor) and Delta
#   minorBkg_impact_bins.csv             yields per bin (main total, minor groups) and Delta
# The black marks (dashed line in the plots per bin) are the relative MC statistical uncertainty of the main backgrounds, for comparison.
# Plots with ROOT + cmsstyle (CMS label and lumi, Petroff colour scheme), as the other plotting scripts.
#
# usage (from plotting/, standalone environment):
#   python3 minorBkg_impact.py --main_folder <main plots folder> --minor_folder <minor plots folder> --lumi 109.82
# other b-tag WP (separate plots, one --outdir per WP): the _BL / _BT regions, labelled with the names of the Medium ones, e.g.
#   python3 minorBkg_impact.py ... --regions CR_AH_BT,CR_SL_BT --region_labels CR_AH,CR_SL --info "b-tag Tight WP" --outdir <folder>/btagTight
import os
import sys
import csv
import optparse
import importlib.util
import numpy as np
import uproot
import ROOT
import cmsstyle as CMS
from PhysicsTools.NanoAODTools.postprocessing.samples.samples import sample_dict
from PhysicsTools.NanoAODTools.postprocessing.samples.samples_minorBkg_2024 import samples_dict_minor_bkg_2024

here            = os.path.dirname(os.path.abspath(__file__))
default_regions = ["SR", "SR_TorXT", "SR_T", "SR_XT", "VR_L", "CR_AH", "CR_SL", "CR_WJ", "CR_ZJ"]
default_main    = ["TT_2024", "TW_2024", "QCD_2024", "WJets_2jets_2024", "ZJetsToNuNu_2jets_2024"]
# groups of minor backgrounds in the plots (stacking order, bottom to top, TLatex labels); colours: the 6-colour Petroff scheme of
# cmsstyle in its order (CMS recommendation, designed for colour-vision deficiencies); the csv files keep every dataset
groups          = [("ttZ",       "t#bar{t}Z",                    ["TTZ_2024"]),
                   ("singletop", "Single top (t, s)",            ["ST_tchannel_2024", "ST_schannel_2024"]),
                   ("ttH",       "t#bar{t}H",                    ["TTH_2024"]),
                   ("ttW",       "t#bar{t}W",                    ["TTW_2024"]),
                   ("diboson",   "Diboson",                      ["WW_2024", "WZ_2024", "ZZ_2024"]),
                   ("rare",      "tZq, tWZ, t#bar{t}t#bar{t}",   ["tZq_2024", "tWZ_2024", "TTTT_2024"])]
colors          = [CMS.p6.kBlue, CMS.p6.kYellow, CMS.p6.kRed, CMS.p6.kGrape, CMS.p6.kGray, CMS.p6.kViolet]
var_labels      = {"MT_T": "M_{T}^{T'} [GeV]", "PuppiMET_T1_pt_nominal": "p_{T}^{miss} [GeV]"}
ytitle          = "Minor / main bkg. [%]"
# binning of the plots per bin: MT_T as in the statistical analysis (and produce_stacks.py), MET from the 250 GeV cut of the regions
var_bins        = {"MT_T": [500, 600, 700, 800, 1000, 1200, 1400, 1600, 1800, 2000],
                   "PuppiMET_T1_pt_nominal": [250, 300, 350, 400, 450, 500, 600, 850]}

usage   = "python3 minorBkg_impact.py --main_folder <folder> --minor_folder <folder> [--lumi 109.82] [--regions SR,SR_TorXT] [--main_regions A,B] [--region_labels A,B] [--info 'b-tag Loose WP'] [--vars MT_T,PuppiMET_T1_pt_nominal] [--outdir <folder>]"
parser  = optparse.OptionParser(usage)
parser.add_option("--era",            dest="era",            type=str,   default="2024",                     help="era: key of lumi_dict in config.yaml (default: %default)")
parser.add_option("--main_folder",    dest="main_folder",    type=str,   default="",                         help="folder with the <sample>.root files of the main backgrounds")
parser.add_option("--minor_folder",   dest="minor_folder",   type=str,   default="",                         help="folder with the <sample>.root files of the minor backgrounds")
parser.add_option("--lumi",           dest="lumi",           type=float, default=-1,                         help="luminosity in fb^-1 (default: lumi_dict[era] of config.yaml); Delta does not depend on it")
parser.add_option("--main_datasets",  dest="main_datasets",  type=str,   default=",".join(default_main),     help="main background datasets (default: %default)")
parser.add_option("--minor_datasets", dest="minor_datasets", type=str,   default="",                         help="minor background datasets (default: the ones of the groups, missing ones skipped and written on the plots)")
parser.add_option("--regions",        dest="regions",        type=str,   default=",".join(default_regions),  help="regions (names of --varfile) separated by commas (default: %default)")
parser.add_option("--main_regions",   dest="main_regions",   type=str,   default="",                         help="names of the same regions in the main histograms, same order as --regions (default: the same names)")
parser.add_option("--region_labels",  dest="region_labels",  type=str,   default="",                         help="labels of the regions in the plots, same order as --regions (default: the region names)")
parser.add_option("--info",           dest="info",           type=str,   default="",                         help="line under the CMS label in every plot, e.g. the b-tag WP (default: none)")
parser.add_option("--var",            dest="var",            type=str,   default="PuppiMET_T1_pt_nominal",   help="variable integrated for the yields per region (default: %default)")
parser.add_option("--vars",           dest="vars",           type=str,   default="MT_T,PuppiMET_T1_pt_nominal", help="variables of the plots per bin, empty for none (default: %default)")
parser.add_option("--varfile",        dest="varfile",        type=str,   default=os.path.join(here, "../variables.py"), help="variables file: flow treatment of the variables")
parser.add_option("--outdir",         dest="outdir",         type=str,   default="",                         help="output folder (default: <minor_folder>/../minorBkg_impact/)")
parser.add_option("--label",          dest="label",          type=str,   default="Simulation Work in Progress", help="extra text under CMS (default: %default)")
(opt, args) = parser.parse_args()

if not opt.main_folder or not opt.minor_folder:
    print("ERROR: give --main_folder and --minor_folder")
    sys.exit(1)
lumi = opt.lumi
if lumi <= 0:
    import yaml
    with open(os.path.join(here, "../config/config.yaml")) as f:
        lumi = (yaml.safe_load(f) or {}).get("plotting", {}).get("lumi_dict", {}).get(opt.era, -1)
    if lumi <= 0:
        print(f"ERROR: give --lumi or fill lumi_dict for {opt.era} in config.yaml")
        sys.exit(1)
regions      = [r for r in opt.regions.split(",") if r]
main_regions = [r for r in opt.main_regions.split(",") if r] or regions
if len(main_regions) != len(regions):
    print("ERROR: --main_regions must have as many regions as --regions")
    sys.exit(1)
region_main  = dict(zip(regions, main_regions))
region_lbls  = [r for r in opt.region_labels.split(",") if r] or regions
if len(region_lbls) != len(regions):
    print("ERROR: --region_labels must have as many labels as --regions")
    sys.exit(1)
region_lbl   = dict(zip(regions, region_lbls))
info_line    = [opt.info] if opt.info else []
outdir       = opt.outdir or os.path.normpath(os.path.join(opt.minor_folder, "..", "minorBkg_impact"))
os.makedirs(outdir, exist_ok=True)

spec      = importlib.util.spec_from_file_location("variables", os.path.abspath(opt.varfile))
variables = importlib.util.module_from_spec(spec)
spec.loader.exec_module(variables)
var_objs  = {v._name: v for v in variables.vars}
plot_vars = [v for v in opt.vars.split(",") if v]
for v in [opt.var] + plot_vars:
    if v not in var_objs:
        print(f"ERROR: {v} is not in {opt.varfile}")
        sys.exit(1)

def components(d):
    return sample_dict[d].components if hasattr(sample_dict[d], "components") else [sample_dict[d]]

def read_hist(folder, label, var, region):
    # (edges, values, variances) per 1 fb^-1 with the flow bins, or None if the file or the histogram is missing.
    # savehisto merges under/overflow into the first/last bin (leaving them in the flow bins too) unless noUnOvFlowbin:
    # the flow bins are then dropped, so that every selected event is counted once
    path = os.path.join(folder, label + ".root")
    if not os.path.exists(path):
        return None
    with uproot.open(path) as f:
        h = None
        for name in (f"{var}_{region}_nominal", f"{var}_{region}"):          # _nominal with --syst
            if name in f:
                h = f[name]
                break
        if h is None:
            return None
        edges, val, var2 = h.axis().edges(), h.values(flow=True).astype(float), h.variances(flow=True).astype(float)
    if not var_objs[var]._noUnOvFlowbin:
        val[0] = val[-1] = var2[0] = var2[-1] = 0.
    return edges, val, var2

def sum_samples(folder, datasets, var, region):
    # sum over the components of the datasets: {dataset: (edges, values, variances)}, missing samples listed
    out, missing = {}, []
    for d in datasets:
        tot = None
        for s in components(d):
            h = read_hist(folder, s.label, var, region)
            if h is None:
                missing.append(s.label)
                continue
            tot = h if tot is None else (tot[0], tot[1] + h[1], tot[2] + h[2])
        if tot is not None:
            out[d] = tot
    return out, missing

def integral(h):
    return h[1].sum() * lumi, np.sqrt(h[2].sum()) * lumi

warned = set()
def rebin(h, new_edges):
    # sums the bins (flow included) into new_edges, whose edges must be bin edges of h: below the first edge dropped,
    # above the last one into the last bin
    edges, val, var2 = h
    lo = np.concatenate(([-np.inf], edges))                  # low edge of every bin, flow bins included
    nv, nv2 = np.zeros(len(new_edges) - 1), np.zeros(len(new_edges) - 1)
    bad = [e for e in new_edges if not np.isclose(edges, e).any()]
    if bad and tuple(bad) not in warned:
        warned.add(tuple(bad))
        print(f"WARNING: {bad} not bin edges of the histograms, their bins are assigned by the low edge")
    for i in range(len(val)):
        if lo[i] < new_edges[0] - 1e-9:
            continue
        j = min(np.searchsorted(new_edges, lo[i] + 1e-9) - 1, len(nv) - 1)
        nv[j] += val[i]
        nv2[j] += var2[i]
    return nv * lumi, np.sqrt(nv2) * lumi

main_datasets  = [d for d in opt.main_datasets.split(",") if d]
minor_datasets = [d for d in opt.minor_datasets.split(",") if d] or [d for g, l, ds in groups for d in ds]
unknown        = [d for d in main_datasets + minor_datasets if d not in sample_dict]
if unknown:
    print(f"ERROR: datasets not in sample_dict: {unknown}")
    sys.exit(1)
group_of = {d: g for g, l, ds in groups for d in ds}
other    = [d for d in minor_datasets if d not in group_of]
if other:
    print(f"ERROR: minor datasets not in the groups of the plots: {other}")
    sys.exit(1)

ROOT.gROOT.SetBatch(True)
ROOT.gErrorIgnoreLevel = ROOT.kWarning          # no "Info in <TCanvas::Print>"
ROOT.TH1.AddDirectory(False)
CMS.SetEnergy(13.6)
CMS.SetLumi(lumi, run=opt.era, round_lumi=1)
CMS.SetExtraText(opt.label)
keep = []                                       # ROOT objects alive until the canvas is saved

def new_canvas(name, xmin, xmax, ymax, xtitle, info):
    # cmsstyle canvas (rectangular, CMS label in the frame top left, lumi on top right), info = lines under the CMS label
    CMS.ResetAdditionalInfo()
    for line in info:
        CMS.AppendAdditionalInfo(line)
    canv = CMS.cmsCanvas(name, xmin, xmax, 0, ymax, xtitle, ytitle, square=False, iPos=11, extraSpace=0.02)
    return canv

def missing_note(canv, missing_ds):
    # datasets not processed yet: small grey text above the frame, top left (the lumi is on the right)
    if not missing_ds:
        return
    t = ROOT.TLatex()
    t.SetNDC()
    t.SetTextFont(42)
    t.SetTextSize(0.03)
    t.SetTextColor(ROOT.kGray + 2)
    t.SetTextAlign(11)
    t.DrawLatex(canv.GetLeftMargin(), 1 - canv.GetTopMargin() + 0.015,
                "not processed yet: " + ", ".join(d.replace("_" + opt.era, "") for d in missing_ds))
    keep.append(t)

def draw_stack(hists, leg):
    # hists = [(TH1, legend label, colour)] bottom to top: stack without gaps between the groups (line of the fill colour),
    # legend from the top of the stack
    for h, l, c in hists:
        h.SetLineColor(c)
        h.SetLineWidth(1)
    hs = CMS.buildTHStack([h for h, l, c in hists], [c for h, l, c in hists], "STACK", FillColor=-1, FillStyle=1001)
    CMS.cmsObjectDraw(hs, "HIST")
    for h, l, c in reversed(hists):
        leg.AddEntry(h, l, "f")
    keep.append(hs)
    return hs

def save(canv, name):
    canv.RedrawAxis()
    for ext in ("png", "pdf"):
        CMS.SaveCanvas(canv, os.path.join(outdir, f"{name}.{ext}"), close=(ext == "pdf"))
    keep.clear()

##### yields per region
res_main, res_minor, miss_main, miss_minor = {}, {}, set(), set()
for r in regions:
    hm, mm   = sum_samples(opt.main_folder, main_datasets, opt.var, region_main[r])
    hn, mn   = sum_samples(opt.minor_folder, minor_datasets, opt.var, r)
    res_main[r]  = {d: integral(h) for d, h in hm.items()}
    res_minor[r] = {d: integral(h) for d, h in hn.items()}
    miss_main   |= set(mm)
    miss_minor  |= set(mn)
if miss_main:
    print(f"ERROR: main background samples without histograms: {sorted(miss_main)}")
    sys.exit(1)
missing_ds = [d for d in minor_datasets if all(d not in res_minor[r] for r in regions)]
partial_ds = [d for d in minor_datasets if d not in missing_ds and any(c.label in miss_minor for c in components(d))]
if missing_ds:
    print(f"WARNING: minor backgrounds without histograms (not processed yet?), skipped: {missing_ds}")
if partial_ds:
    print(f"WARNING: minor backgrounds with some components missing, NOT complete in the plots: {partial_ds} ({sorted(miss_minor)})")

main_tot  = {r: sum(v[0] for v in res_main[r].values()) for r in regions}
main_err  = {r: np.sqrt(sum(v[1] ** 2 for v in res_main[r].values())) for r in regions}
delta_grp = {r: {g: 100. * sum(res_minor[r].get(d, (0., 0.))[0] for d in ds) / main_tot[r] for g, l, ds in groups} for r in regions}

with open(os.path.join(outdir, f"minorBkg_impact_{opt.var}.csv"), "w", newline="") as fcsv:
    w = csv.writer(fcsv)
    w.writerow(["region", "kind", "dataset", "yield", "stat", "percent_of_main"])
    for r in regions:
        for d, (y, e) in res_main[r].items():
            w.writerow([r, "main", d, f"{y:.6g}", f"{e:.6g}", f"{100. * y / main_tot[r]:.4g}"])
        w.writerow([r, "main", "total", f"{main_tot[r]:.6g}", f"{main_err[r]:.6g}", "100"])
        for d, (y, e) in res_minor[r].items():
            w.writerow([r, "minor", d, f"{y:.6g}", f"{e:.6g}", f"{100. * y / main_tot[r]:.4g}"])
        w.writerow([r, "minor", "total", f"{sum(v[0] for v in res_minor[r].values()):.6g}", f"{np.sqrt(sum(v[1] ** 2 for v in res_minor[r].values())):.6g}",
                    f"{sum(delta_grp[r].values()):.4g}"])

##### summary plot: Delta per region
# one bar per region (width 0.6, centred in [i, i+1]): histograms with a bin for every bar and empty bins between them
nreg    = len(regions)
bar_ed  = np.array([0.] + [e for i in range(nreg) for e in (i + 0.2, i + 0.8)] + [float(nreg)])
bottom  = np.zeros(nreg)
hists   = []
for (g, l, ds), c in zip(groups, colors):
    if all(d in missing_ds for d in ds if d in minor_datasets):
        continue
    vals = np.array([delta_grp[r][g] for r in regions])
    h    = ROOT.TH1D(f"summary_{g}", "", len(bar_ed) - 1, bar_ed)
    for i, v in enumerate(vals):
        h.SetBinContent(2 * i + 2, max(v, 0.))          # tiny negative yields (negative weights) not stacked
    hists.append((h, l, c))
    bottom += vals
stat = np.array([100. * main_err[r] / main_tot[r] for r in regions])
ymax = max(bottom.max(), stat.max()) * 1.75
canv = new_canvas(f"summary_{opt.var}", 0, nreg, ymax, "", info_line)
frame = CMS.GetCmsCanvasHist(canv)
frame.SetBins(nreg, 0, nreg)
for i, r in enumerate(regions):
    frame.GetXaxis().SetBinLabel(i + 1, region_lbl[r])
frame.GetXaxis().SetLabelSize(0.05)
frame.GetXaxis().LabelsOption("h")
leg = CMS.cmsLeg(0.51, 0.71, 0.95, 0.90, textSize=0.030, columns=2)
draw_stack(hists, leg)
# MC stat. unc. of the main backgrounds: a black mark as wide as the bar
g_stat = ROOT.TGraphErrors(nreg, np.arange(nreg) + 0.5, stat, np.full(nreg, 0.3), np.zeros(nreg))
CMS.cmsObjectDraw(g_stat, "PZ", MarkerSize=0, LineColor=ROOT.kBlack, LineWidth=3)
leg.AddEntry(g_stat, "MC stat. unc. main bkg.", "l")
lab = ROOT.TLatex()
lab.SetTextFont(42)
lab.SetTextSize(0.033)
lab.SetTextAlign(21)
for i, (b, s) in enumerate(zip(bottom, stat)):
    # the total goes above the MC-stat mark when the mark is just above the bar, so they do not overlap
    ylab = s + 0.025 * ymax if b <= s < b + 0.07 * ymax else b + 0.01 * ymax
    lab.DrawLatex(i + 0.5, ylab, f"+{b:.2f}%" if b < 10 else f"+{b:.1f}%")
keep.extend([frame, leg, g_stat, lab] + [h for h, l, c in hists])
missing_note(canv, missing_ds)
save(canv, f"summary_{opt.var}")
print(f"written: {outdir}/summary_{opt.var}.png/.pdf, minorBkg_impact_{opt.var}.csv")

##### plots per bin: Delta per bin of every variable in every region
rows = []
for v in plot_vars:
    edges = np.array(var_bins.get(v, []), dtype=float)
    for r in regions:
        hm, mm = sum_samples(opt.main_folder, main_datasets, v, region_main[r])
        hn, mn = sum_samples(opt.minor_folder, minor_datasets, v, r)
        if mm or not hm:
            print(f"WARNING: {v} in {r}: main histograms missing ({sorted(set(mm))[:3]}...), skipped")
            continue
        if not len(edges):
            edges = np.array(next(iter(hm.values()))[0], dtype=float)
        main_v  = np.zeros(len(edges) - 1)
        main_e2 = np.zeros(len(edges) - 1)
        for h in hm.values():
            y, e     = rebin(h, edges)
            main_v  += y
            main_e2 += e ** 2
        grp_v = {g: np.zeros(len(edges) - 1) for g, l, ds in groups}
        for d, h in hn.items():
            grp_v[group_of[d]] += rebin(h, edges)[0]
        with np.errstate(divide="ignore", invalid="ignore"):
            dlt  = {g: np.where(main_v > 0, 100. * grp_v[g] / main_v, 0.) for g, l, ds in groups}
            stat = np.where(main_v > 0, 100. * np.sqrt(main_e2) / main_v, 0.)
        for i in range(len(edges) - 1):
            rows.append([v, r, edges[i], edges[i + 1], f"{main_v[i]:.6g}", f"{np.sqrt(main_e2[i]):.6g}"] +
                        [f"{grp_v[g][i]:.6g}" for g, l, ds in groups] + [f"{sum(dlt[g][i] for g, l, ds in groups):.4g}"])
        bottom = np.zeros(len(edges) - 1)
        hists  = []
        for (g, l, ds), c in zip(groups, colors):
            if all(d in missing_ds for d in ds if d in minor_datasets):
                continue
            h = ROOT.TH1D(f"{v}_{r}_{g}", "", len(edges) - 1, edges)
            for i, val in enumerate(dlt[g]):
                h.SetBinContent(i + 1, max(val, 0.))    # tiny negative yields (negative weights) not stacked
            hists.append((h, l, c))
            bottom += dlt[g]
        h_stat = ROOT.TH1D(f"{v}_{r}_stat", "", len(edges) - 1, edges)
        for i, val in enumerate(stat):
            h_stat.SetBinContent(i + 1, val)
        ymax = max(bottom.max(), stat.max(), 1e-3) * 1.6
        canv = new_canvas(f"{v}_{r}", edges[0], edges[-1], ymax, var_labels.get(v, v), [region_lbl[r]] + info_line + ["last bin: overflow included"])
        leg  = CMS.cmsLeg(0.51, 0.71, 0.95, 0.90, textSize=0.030, columns=2)
        draw_stack(hists, leg)
        CMS.cmsDraw(h_stat, "HIST", msize=0, lcolor=ROOT.kBlack, lstyle=ROOT.kDashed, lwidth=3, fstyle=0)
        leg.AddEntry(h_stat, "MC stat. unc. main bkg.", "l")
        keep.extend([leg, h_stat] + [h for h, l, c in hists])
        missing_note(canv, missing_ds)
        save(canv, f"{v}_{r}")
    print(f"written: {outdir}/{v}_<region>.png/.pdf")
if rows:
    with open(os.path.join(outdir, "minorBkg_impact_bins.csv"), "w", newline="") as fcsv:
        w = csv.writer(fcsv)
        w.writerow(["variable", "region", "bin_low", "bin_high", "main_yield", "main_stat"] + [f"minor_{g}" for g, l, ds in groups] + ["delta_percent"])
        w.writerows(rows)
    print(f"written: {outdir}/minorBkg_impact_bins.csv")
