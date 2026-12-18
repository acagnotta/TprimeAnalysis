#!/usr/bin/env python3
import ROOT
import os
import sys
sys.path.append('../')
from make_stack import make_stack_with_ratio
from samples.samples import *
import importlib.util
# from variables import *
import copy
import json
import numpy as np
import cmsstyle as CMS
import array
ROOT.gROOT.SetBatch()
ROOT.gStyle.SetOptStat(0)
ROOT.TH1.AddDirectory(False)
import yaml
import optparse
import math

config = {}
config_paths = os.environ.get('PWD')+'/../config/config.yaml'
if os.path.exists(config_paths):
    with open(config_paths, "r") as _f:
        config = yaml.safe_load(_f) or {}
    print(f"Loaded config file from {config_paths}")
else:
    print(f"Config file not found in {config_paths}, exiting")
    sys.exit(1)


usage                   = 'python3 produce_stacks.py --era <era> --subera <subera>'
parser                  = optparse.OptionParser(usage)
parser.add_option("--era",          dest="era",         type="string",                                                  help="era tag: 2022, 2022EE, 2023, 2023postBPix, Full2022, Full2023, Full2022_Full2023")
parser.add_option("--subera",       dest="subera",      type="string",  default="",                                     help="Sub-era tag: C, D, E, ...")
parser.add_option('--varfile',      dest='varfile',     type=str,       default="../variables.py",                      help='Path to the variable file')
parser.add_option('--scale-process', dest='scale_process', type=str,   default="",                                     help='Scale factors for background processes (nominal and systematic variations), e.g. "WJets=2.57,ZJetsToNuNu=1.38": key = process prefix as in labels_dict; the factor is written in the legend')
parser.add_option('--stack-tag',    dest='stack_tag',   type=str,       default="",                                     help='Output subfolder stacks_<tag>/ instead of stacks/ (e.g. WZscaled), so the nominal stacks are not overwritten')
(opt, args)             = parser.parse_args()
################## input parameters
extraText                           = "Work in Progress"
extraSpace                          = 0.1
iPos                                = 0                 # Position of the legend (0: top-right, 1: top-left, etc.)
blind                               = False             # Set to True if you want to blind the data
scale_signals                       = config["plotting"]["scale_signals"]                # Scaling factor for the signals
era                                 = opt.era
subera                              = opt.subera
scale_process                       = {k.strip(): float(v) for k, v in (kv.split("=") for kv in opt.scale_process.split(",") if kv.strip())}

#### LOAD variables.py ####
varfile         = opt.varfile
variables_path  = os.path.abspath(varfile)
spec            = importlib.util.spec_from_file_location("variables", variables_path)
variables       = importlib.util.module_from_spec(spec)
spec.loader.exec_module(variables)
cut             = variables.requirements  # ---> see variables.py
regions         = variables.regions       # ---> see variables.py
vars            = variables.vars          # ---> variables.py
var2d           = variables.vars2D        # ---> variables.py
plot_logy       = getattr(variables, "plot_logy", True)  # optional in variables.py, False for linear y-axis

def is_blinded_region(r):
    # All the signal regions (SR*) are always blinded, also the ones without top requirement (they contain the
    # events of the SR with a top); the VR (top L) and the CRs are not
    return r.startswith("SR")




lumi_dict                           = config["plotting"]["lumi_dict"]
lumi_dict["Full2022"]               = lumi_dict["2022"] + lumi_dict["2022EE"]
lumi_dict["Full2023"]               = lumi_dict["2023"] + lumi_dict["2023postBPix"]
lumi_dict["Full2022_Full2023"]      = lumi_dict["Full2022"] + lumi_dict["Full2023"]


folder_dict                         = config["plotting"]["folder_dict"]
folder_www_dict                     = config["plotting"]["folder_www_dict"] 


datasets_dict                       = config["plotting"]["datasets_to_plot"]
datasets_dict["Full2022"]           = datasets_dict["2022"] + datasets_dict["2022EE"]
datasets_dict["Full2023"]           = datasets_dict["2023"] + datasets_dict["2023postBPix"]
datasets_dict["Full2022_Full2023"]  = datasets_dict["Full2022"] + datasets_dict["Full2023"]

json_file_dict                      = config["dict_samples"]

colors_bkg                          = ["#e42536", "#ffcc00", "#bebdb8", "#86c8dd", "#caeba5"]
style_signals_dict                  = {
                                        "T (0.7TeV) #rightarrow tZ":  {"style": "hist",   "msize": 0,    "lcolor": ROOT.kGreen,      "lwidth": 2, "fstyle": 0, "lstyle": ROOT.kSolid},
                                        "T (1.0TeV) #rightarrow tZ":  {"style": "hist",   "msize": 0,    "lcolor": ROOT.kGreen+1,    "lwidth": 2, "fstyle": 0, "lstyle": ROOT.kDashed},
                                        "T (1.5TeV) #rightarrow tZ":  {"style": "hist",   "msize": 0,    "lcolor": ROOT.kAzure+2,    "lwidth": 2, "fstyle": 0, "lstyle": ROOT.kSolid},
                                        "T (1.8TeV) #rightarrow tZ":  {"style": "hist",   "msize": 0,    "lcolor": ROOT.kGreen+2,    "lwidth": 2, "fstyle": 0, "lstyle": ROOT.kDotted},
                                        "T (2.0TeV) #rightarrow tZ":  {"style": "hist",   "msize": 0,    "lcolor": ROOT.kViolet+1,   "lwidth": 2, "fstyle": 0, "lstyle": ROOT.kDotted},
                                        "tDM (m_{#phi}=50 GeV, m_{#chi}=1 GeV)":    {"style": "hist",   "msize": 0,    "lcolor": ROOT.kMagenta,    "lwidth": 2, "fstyle": 0, "lstyle": ROOT.kSolid},
                                        "tDM (m_{#phi}=200 GeV, m_{#chi}=1 GeV)":   {"style": "hist",   "msize": 0,    "lcolor": ROOT.kMagenta+1,  "lwidth": 2, "fstyle": 0, "lstyle": ROOT.kDashed},
                                        "tDM (m_{#phi}=500 GeV, m_{#chi}=1 GeV)":   {"style": "hist",   "msize": 0,    "lcolor": ROOT.kMagenta+2,  "lwidth": 2, "fstyle": 0, "lstyle": ROOT.kDotted},
                                        "tDM (m_{#phi}=1000 GeV, m_{#chi}=1 GeV)":  {"style": "hist",   "msize": 0,    "lcolor": ROOT.kMagenta+3,  "lwidth": 2, "fstyle": 0, "lstyle": ROOT.kDashDotted},
                                    }
labels_dict                         = {
                                        "TT":               "t#bar{t}",
                                        "TW":               "tW",
                                        "QCD":              "QCD",
                                        "ZJetsToNuNu":      "Z (#nu#nu) + Jets",
                                        "WJets":            "W (#it{l}#nu) + Jets",
                                        "TprimeToTZ_700":   "T (0.7TeV) #rightarrow tZ",
                                        "TprimeToTZ_1000":  "T (1.0TeV) #rightarrow tZ",
                                        "TprimeToTZ_1500":  "T (1.5TeV) #rightarrow tZ",
                                        "TprimeToTZ_1800":  "T (1.8TeV) #rightarrow tZ",
                                        "TprimeToTZ_2000":  "T (2.0TeV) #rightarrow tZ",
                                        "tDM_mPhi50":       "tDM (m_{#phi}=50 GeV, m_{#chi}=1 GeV)",
                                        "tDM_mPhi200":      "tDM (m_{#phi}=200 GeV, m_{#chi}=1 GeV)",
                                        "tDM_mPhi500":      "tDM (m_{#phi}=500 GeV, m_{#chi}=1 GeV)",
                                        "tDM_mPhi1000":     "tDM (m_{#phi}=1000 GeV, m_{#chi}=1 GeV)",
                                    }

systematics_dict                        = config["plotting"]["systematics"]
systematics_dict["Full2022"]            = list(set(systematics_dict["2022"]) & set(systematics_dict["2022EE"]))
systematics_dict["Full2023"]            = list(set(systematics_dict["2023"]) & set(systematics_dict["2023postBPix"]))
systematics_dict["Full2022_Full2023"]   = list(set(systematics_dict["Full2022"]) & set(systematics_dict["Full2023"]))
systematics                             = [f"{syst}_{variation}" for syst in systematics_dict[era] for variation in ["up", "down"]]
if len(systematics) == 0:
    systErr     = False
    print(f"No systematics to be added for year {era}")
else:
    systErr     = True
    print(f"Systematics to be added for year {era}: {systematics}")

if scale_signals != 1:
    style_signals_dict = {key+f" [x{scale_signals}]": style_signals_dict[key] for key in style_signals_dict}
    for key in labels_dict:
        if ("Tprime" in key) or ("tDM" in key):
            labels_dict[key] = labels_dict[key] + f" [x{scale_signals}]"
for key, factor in scale_process.items():                   # --scale-process: e.g. rateParams from a fit applied to WJets/ZJets
    if key not in labels_dict:
        print(f"--scale-process: unknown process {key}, known: {list(labels_dict)}, exiting")
        sys.exit(1)
    labels_dict[key] = labels_dict[key] + f" [x{factor:g}]"
if scale_process:
    print(f"Backgrounds scaled by: {scale_process}")





############### SETTINGS ############### 
tot_lumi        = lumi_dict[era + (f"_{subera}" if subera!="" else "")]
json_file       = json_file_dict[era]
datasets        = datasets_dict[era]
print("Datasets to be processed: {}".format(datasets))
if subera != "": # if subera is specified, filter the DATA datasets to include only those corresponding to the specified sub-era, e.g.: DataJetMET_2024 -> DataJetMETC_0_2024, DataJetMETC_1_2024
    for dataset_label in datasets:
        if "Data" in dataset_label:
            datasets.remove(dataset_label)
            d                   = sample_dict[dataset_label]
            if hasattr(d, "components"):
                s_list      = d.components
            else:
                s_list      = [d]
            for c in s_list:
                if subera in c.runP:
                    datasets.append(c.label)
                else:
                    continue
        else:
            continue
run2            = False
run3            = not run2
folder          = folder_dict[era]
folder_www      = folder_www_dict[era]
repostack_www   = folder_www + ("stacks" if subera=="" else f"stacks_era{subera}") + (f"_{opt.stack_tag}" if opt.stack_tag else "") + "/" 

if not os.path.exists(folder):
    os.makedirs(folder, exist_ok=True)
if not os.path.exists(folder_www):
    os.makedirs(folder_www, exist_ok=True)
if not os.path.exists(repostack_www):
    os.makedirs(repostack_www, exist_ok=True)
    print("Created folder 'stacks' at ", folder_www)






# Load the JSON file
if isinstance(json_file, list):                 # multiple json files, when combining years
    samples = {}
    for jf in json_file:
        with open(jf, "r") as file:
            samples.update(json.load(file))
elif isinstance(json_file, str):                # single json file, when running on a single era/year
    with open(json_file, "r") as file:
        samples = json.load(file)

print("Parameters setted")
print("era+subera       = {}".format(era + (f"_{subera}" if subera!="" else "")))
print("cut              = {}".format(cut))
print("lumi (fb)        = {}".format(str(tot_lumi)))
print("input datasets   = {}".format(datasets))
print("blind            = {}".format(blind))

################# variables & regions definition --> defined in variables.py 
# print("Producing histos:  {}".format([v._name for v in vars[1:]]))
# print("Regions:           {}".format(regions.keys()))

################### utils ###################
def cut_string(cut):
    return cut.replace(" ", "").replace("&&","_").replace(">","_g_").replace(".","_").replace("==","_e_").replace("<", "_l_")

###############################################
################## MAIN CODE ##################
###############################################
inFilePath          = {"Data": [], "signal": [], "bkg": []}
inFile              = {"Data": [], "signal": [], "bkg": []}
inSample            = {"Data": [], "signal": [], "bkg": []}
cut_tag             = cut_string(cut)

for dat in datasets:
    era             = dat.split("_")[-1]
    folder_tmp      = folder_dict[era]
    repohisto_tmp   = folder_tmp + "plots/"
    # repohisto_tmp   = folder_tmp + "plots_rescaled_to_lumi/"
    d               = sample_dict[dat]
    if hasattr(d, "components"):
        s_list      = d.components
    else:
        s_list      = [d]
    for s in s_list:
        if "Data" in s.label:
            inFilePath["Data"].append(repohisto_tmp + s.label + ".root")
            inFile["Data"].append(ROOT.TFile.Open(repohisto_tmp + s.label + ".root"))
            inSample["Data"].append(s)
        elif "tDM" in s.label or "Tprime" in s.label:
            inFilePath["signal"].append(repohisto_tmp + s.label + ".root")
            inFile["signal"].append(ROOT.TFile.Open(repohisto_tmp + s.label + ".root"))
            inSample["signal"].append(s)
        else:
            inFilePath["bkg"].append(repohisto_tmp + s.label + ".root")
            inFile["bkg"].append(ROOT.TFile.Open(repohisto_tmp + s.label + ".root"))
            inSample["bkg"].append(s)


### rebinning for MT ###
MT_T_xbins          = array.array('d', [500, 600, 700, 800, 1000, 1200, 1400, 1600, 1800, 2000])  # same binning as the statistical analysis
PuppiMET_pt_xbins   = array.array('d', [200, 250, 300, 350, 400, 450, 500, 600, 850])

def MET_xbins(histo):
    # edges of PuppiMET_pt_xbins inside the x axis of histo: the MET histograms start at 200 GeV since the MET>200 regions
    # (variables.py, Nov 2026), at 250 GeV in the older productions, where the 200 edge would make the Rebin fail
    xmin = histo.GetXaxis().GetXmin()
    return array.array('d', [x for x in PuppiMET_pt_xbins if x >= xmin])


for v in vars:
# for v in [var for var in vars if var._name == "MT_T"]:
# for v in [var for var in vars if var._name == "PuppiMET_T1_pt_nominal"]:
# for v in [var for var in vars if var._name in ["LeadingFatJetPt_msoftdrop", "FatJet_msoftdrop_nominal"]]:
# for v in [var for var in vars if var._name in ["MT_T", "PuppiMET_T1_pt_nominal"]]:
    for r in regions.keys():
    # for r in ["SR_BL_T"]:
    # for r in ["CR_AH_BL"]:
    # for r in ["CR_SL_BL"]:
    # for r in ["VR_BL_L"]:
    # for r in ["CR_WJ_BL"]:
        ###############################################
        ############ PreProcess Histograms ############
        ############ normalization to Lumi ############
        ###############################################
        ROOT.TH1.SetDefaultSumw2()
        histo_bkg_dict                  = {}
        histo_bkg_dict["nominal"]       = {labels_dict[p]: None for p in ["TT", "TW", "QCD", "ZJetsToNuNu", "WJets"]}  # stack order
        histo_bkg_dict["err_syst"]      = None
        histo_data                      = None
        histo_signals_dict              = {}

        # print(f"Processing variable {v._name} in region {r}")

        ##### Normalize Signals (Lumi) ######
        # print("Processing Signals")
        for i, (f,s) in enumerate(zip(inFile["signal"], inSample["signal"])):
            histo_name                          = v._name+"_"+r+"_"+"nominal"
            tmp                                 = None
            tmp                                 = copy.deepcopy(ROOT.TH1D(f.Get(histo_name)))
            era                                 = s.label.split("_")[-1]

            lumi                                = tot_lumi if subera else lumi_dict[era]
            if v._name == "MT_T":
                tmp_                            = tmp.Rebin(len(MT_T_xbins)-1, histo_name+"_", MT_T_xbins)
                tmp                             = copy.deepcopy(tmp_)
                tmp.SetName(histo_name)
            elif v._name == "PuppiMET_T1_pt_nominal":
                tmp_                            = tmp.Rebin(len(MET_xbins(tmp))-1, histo_name+"_", MET_xbins(tmp))
                tmp                             = copy.deepcopy(tmp_)
                tmp.SetName(histo_name)
            if len(samples[s.label][s.label]["ntot"]):
                tmp.Scale(lumi)
                tmp                             = copy.deepcopy(tmp)
            else:
                continue
            leg_label                           = labels_dict["_".join(s.label.split("_")[:2])]
            if scale_signals != 1:
                tmp.Scale(scale_signals)                                        # scale signals for better visibility in the stack plots
            if leg_label not in histo_signals_dict:
                histo_signals_dict[leg_label]   = copy.deepcopy(tmp)
            else:
                histo_signals_dict[leg_label].Add(copy.deepcopy(tmp))
        # print("Finished Processing Signals\n")

        ##### Normalize Backgrounds (Lumi) ######
        # print("Processing Backgrounds")
        # NOMINAL #
        err_dict_SystSampleBin              = {syst: {} for syst in systematics}
        for i, (f,s) in enumerate(zip(inFile["bkg"], inSample["bkg"])):
            histo_name                      = v._name+"_"+r+"_"+"nominal"
            tmp                             = copy.deepcopy(ROOT.TH1D(f.Get(histo_name)))
            era                             = s.label.split("_")[-1]
            lumi                            = tot_lumi if subera else lumi_dict[era]
            if v._name == "MT_T":
                tmp_                        = tmp.Rebin(len(MT_T_xbins)-1, histo_name+"_", MT_T_xbins)
                tmp                         = copy.deepcopy(tmp_)
                tmp.SetName(histo_name)
            elif v._name == "PuppiMET_T1_pt_nominal":
                tmp_                        = tmp.Rebin(len(MET_xbins(tmp))-1, histo_name+"_", MET_xbins(tmp))
                tmp                         = copy.deepcopy(tmp_)
                tmp.SetName(histo_name)
            if len(samples[s.label][s.label]["ntot"]):
                tmp.Scale(lumi)
                tmp.Scale(scale_process.get(s.process.split("_")[0], 1.0))
            else:
                continue
            tmp_nom                         = copy.deepcopy(tmp)
            nbins                           = tmp_nom.GetNbinsX()
            leg_label                       = labels_dict[s.process.split("_")[0]]
            if histo_bkg_dict["nominal"][leg_label] is None:
                histo_bkg_dict["nominal"][leg_label]   = copy.deepcopy(tmp_nom)
            else:
                histo_bkg_dict["nominal"][leg_label].Add(copy.deepcopy(tmp_nom))
            
            
            
            # SYSTEMATICS #
            for syst in systematics:
                err_dict_SystSampleBin[syst][s.label]     = []
                histo_name                  = v._name+"_"+r+"_"+syst
                tmp                         = copy.deepcopy(ROOT.TH1D(f.Get(histo_name)))
                if v._name == "MT_T":
                    tmp_                    = tmp.Rebin(len(MT_T_xbins)-1, histo_name+"_", MT_T_xbins)
                    tmp                     = copy.deepcopy(tmp_)
                    tmp.SetName(histo_name)
                elif v._name == "PuppiMET_T1_pt_nominal":
                    tmp_                    = tmp.Rebin(len(MET_xbins(tmp))-1, histo_name+"_", MET_xbins(tmp))
                    tmp                     = copy.deepcopy(tmp_)
                    tmp.SetName(histo_name)
                if len(samples[s.label][s.label]["ntot"]):
                    tmp.Scale(lumi)
                    tmp.Scale(scale_process.get(s.process.split("_")[0], 1.0))
                else:
                    continue
                tmp_syst                    = copy.deepcopy(tmp)

                for bin in range(1, nbins+1):
                    value_nom               = tmp_nom.GetBinContent(bin)
                    value_syst              = tmp_syst.GetBinContent(bin)
                    err_dict_SystSampleBin[syst][s.label].append(value_nom - value_syst)
        
        # Combine systematic errors from different backgrounds in quadrature #
        errSyst_up                      = []
        errSyst_down                    = []
        err_dict_SystBin                = {}
        for syst in systematics:
            err_dict_SystBin[syst]      = []
            for bin in range(nbins):
                err_dict_SystBin[syst].append(math.hypot(*[err_dict_SystSampleBin[syst][s.label][bin] for s in inSample["bkg"]]))
        
        for bin in range(nbins):
            # print(f"eyU in bin {bin} --> {[err_dict_SystSampleBin[syst][s.label][bin] for s in inSample['bkg'] for syst in systematics if 'up' in syst]}")
            # print(f"eyD in bin {bin} --> {[err_dict_SystSampleBin[syst][s.label][bin] for s in inSample['bkg'] for syst in systematics if 'down' in syst]}")
            errSyst_up.append(math.hypot(*[err_dict_SystBin[syst][bin] for syst in systematics if "up" in syst]))
            errSyst_down.append(math.hypot(*[err_dict_SystBin[syst][bin] for syst in systematics if "down" in syst]))

        # print(f"err_dict_SystSampleBin: {err_dict_SystSampleBin}")
        # print(f"err_dict_SystBin:       {err_dict_SystBin}")
        # print(f"errSyst_up:             {errSyst_up}")
        # print(f"errSyst_down:           {errSyst_down}")

        
        # histo_bkg_dict["err_syst"] = ROOT.TGraphAsymmErrors(nbins,
        #                                                     array.array("d", [tmp_nom.GetBinCenter(bin) for bin in range(1, nbins+1)]),
        #                                                     array.array("d", [0.0 for bin in range(nbins)]),
        #                                                     array.array("d", [tmp_nom.GetBinWidth(bin)/2.0 for bin in range(1, nbins+1)]),
        #                                                     array.array("d", [tmp_nom.GetBinWidth(bin)/2.0 for bin in range(1, nbins+1)]),
        #                                                     array.array("d", errSyst_up),
        #                                                     array.array("d", errSyst_down)
        #                                                     ) # n, x, y, exl, exh, eyl, eyh
        # print(array.array("d", [tmp_nom.GetBinLowEdge(bin) for bin in range(1, nbins+2)]))
        histo_bkg_dict["err_syst_up"]   = ROOT.TH1D(v._name+"_"+r+"_"+"err_syst_up", "", nbins, array.array("d", [tmp_nom.GetBinLowEdge(bin) for bin in range(1, nbins+2)]))
        histo_bkg_dict["err_syst_down"] = ROOT.TH1D(v._name+"_"+r+"_"+"err_syst_down", "", nbins, array.array("d", [tmp_nom.GetBinLowEdge(bin) for bin in range(1, nbins+2)]))
        for bin in range(1, nbins+1):
            histo_bkg_dict["err_syst_up"].SetBinContent(bin, errSyst_up[bin-1])
            # histo_bkg_dict["err_syst_up"].SetBinError(bin, 0.0)
            histo_bkg_dict["err_syst_down"].SetBinContent(bin, -errSyst_down[bin-1])
            # histo_bkg_dict["err_syst_down"].SetBinError(bin, 0.0)
        # print("Finished Processing Backgrounds\n")

        ##### Data #####
        # print("Processing Data")
        if (not blind) and (not is_blinded_region(r)):
            if not v._MConly:
                histo_name                          = v._name+"_"+r
                for f, s in zip(inFile["Data"], inSample["Data"]):
                    tmp                             = copy.deepcopy(ROOT.TH1D(f.Get(histo_name)))
                    if v._name == "MT_T":
                        tmp_                        = tmp.Rebin(len(MT_T_xbins)-1, histo_name+"_", MT_T_xbins)
                        tmp                         = copy.deepcopy(tmp_)
                        tmp.SetName(histo_name)
                    elif v._name == "PuppiMET_T1_pt_nominal":
                        tmp_                        = tmp.Rebin(len(MET_xbins(tmp))-1, histo_name+"_", MET_xbins(tmp))
                        tmp                         = copy.deepcopy(tmp_)
                        tmp.SetName(histo_name)
                    if histo_data is None:
                        histo_data                  = copy.deepcopy(tmp)
                    else:
                        histo_data.Add(copy.deepcopy(tmp))
        # print("Finished Processing Data\n")


        ###############################
        ########## DRAW STEP ##########
        ###############################

        ##### Drawing Options ######
        if not plot_logy:
            logy    = False
        elif v._name in ["LeadingFatJetPt_msoftdrop", "FatJet_msoftdrop_nominal"]:
            # logy    = False
            logy    = False
        elif "SR" in r:
            # logy = False
            logy    = True
        else:
            logy    = True

        ##### X-axis ######
        xTitle              = v._title
        xMin                = v._xmin
        xMax                = v._xmax
        if "msoftdrop" in v._name:
            xMin            = 72
            xMax            = 108

        ##### Y-axis ######
        yTitle              = "Events"
        # if (not blind) and not ("SR" in r) and (not v._MConly):
        if (not blind) and (not is_blinded_region(r)) and (not v._MConly):
            if histo_data is not None:
                yMax            = max(sum([histo_bkg_dict["nominal"][process].GetMaximum() for process in histo_bkg_dict["nominal"]]), histo_data.GetMaximum())
            else:
                yMax            = sum([histo_bkg_dict["nominal"][process].GetMaximum() for process in histo_bkg_dict["nominal"]])
            if len(histo_signals_dict) != 0:
                yMin        = min([h.GetMinimum() for label,h in histo_signals_dict.items()])
            else:
                if logy:
                    yMin    = 1e-1
                else:
                    yMin    = 0
        
        else:
            yMax            = sum([histo_bkg_dict["nominal"][process].GetMaximum() for process in histo_bkg_dict["nominal"]])
            if len(histo_signals_dict) != 0:
                yMin        = min([h.GetMinimum() for label,h in histo_signals_dict.items()])
            else:
                if logy:
                    yMin    = 1e-1
                else:
                    yMin    = 0

        if logy:
            yMax            = yMax*100
            yMin            = yMin
        else:
            yMax            = yMax*1.6
            yMin            = yMin*0.5
        
        if v._name in ["LeadingFatJetPt_msoftdrop", "FatJet_msoftdrop_nominal"]:
            if r=="CR_AH_BL":
                yMax        = 1300
                yMin        = 0
            elif r=="CR_WJ_BL":
                yMax        = 4000
                yMin        = 0
            elif r=="CR_SL_BL":
                yMax        = 1e4
                yMin        = 0
            elif r in ["SR_BL", "CR_ZJ_BL"]:
                yMax        = 200
                yMin        = 0

        ##### Ratio Plot ######
        rTitle          = "Data / MC"
        rMin            = 0.0
        rMax            = 2.0


        ##### Drawing Stacks ######
        canv_name       = "canvas_"+v._name+"_"+r+"_"+"nominal"
        dicanv          = make_stack_with_ratio(
                                                canv_name           = canv_name,
                                                histo_bkg_dict      = histo_bkg_dict,
                                                histo_data          = histo_data,
                                                histo_signals_dict  = histo_signals_dict,
                                                region              = r,
                                                xMin                = xMin,
                                                xMax                = xMax,
                                                yMin                = yMin,
                                                yMax                = yMax,
                                                rMin                = rMin,
                                                rMax                = rMax,
                                                xTitle              = xTitle,
                                                yTitle              = yTitle,
                                                rTitle              = rTitle,
                                                extraText           = extraText,
                                                lumi                = tot_lumi,
                                                extraSpace          = extraSpace,
                                                iPos                = iPos,
                                                logy                = logy,
                                                repo                = repostack_www,
                                                colors_bkg          = colors_bkg,
                                                style_signals_dict  = style_signals_dict,
                                                signals_factor      = scale_signals,
                                                systErr             = systErr
                                                )