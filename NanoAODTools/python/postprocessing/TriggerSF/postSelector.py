import ROOT
ROOT.gStyle.SetOptStat(0)
import sys
import os
import optparse
import json
import numpy as np
import math
import shutil
from datetime import datetime
from PhysicsTools.NanoAODTools.postprocessing.samples.samples import *
from PhysicsTools.NanoAODTools.postprocessing.variables import *
from PhysicsTools.NanoAODTools.postprocessing.postselection.utils.bookhisto2D import bookhisto2D
from PhysicsTools.NanoAODTools.postprocessing.postselection.utils.savehisto2d import savehisto2d
sys.path.append('../')

username = str(os.environ.get('USER'))
inituser = str(os.environ.get('USER')[0])
uid      = int(os.getuid())
WorkDir  = os.environ["PWD"]

usage                   = 'python3 postSelector.py -d <datasets> --dict_samples_file <dict_samples_file> --hist_folder <hist_folder> --nfiles_max <nfiles_max>'
parser                  = optparse.OptionParser(usage)
parser.add_option('-d', '--datasets',           dest='datasets',            type=str,               default="QCD_2023",                             help='Datasets to process, in the form: QCD_2023,TT_2023...')
parser.add_option(      '--dict_samples_file',  dest='dict_samples_file',   type=str,               default="../samples/dict_samples_2023.json",    help='Path to the JSON file containing the sample definitions')
parser.add_option(      '--hist_folder',        dest='hist_folder',         type=str,               default="",                                     help='Folder where to save the histograms')
parser.add_option(      '--nfiles_max',         dest='nfiles_max',          type=int,               default=1,                                      help='Max number of files to process per sample')
parser.add_option(      '--partsize',           dest='partsize',            type=int,               default=-1,                                     help='split mode: number of files of this part (with --firstfile, --npart); the MC is normalized to ALL the files of the sample (the parts are summed by postSelector_submitter.py -m h); output in <hist_folder>/parts/<sample>_part<npart>.root and _2D.root')
parser.add_option(      '--firstfile',          dest='firstfile',           type=int,               default=0,                                      help='split mode: index of the first file of this part')
parser.add_option(      '--npart',              dest='npart',               type=int,               default=0,                                      help='split mode: number of this part (output name)')
parser.add_option(      '--tmpfold',            dest='tmpfold',             action='store_true',    default=False,                                  help='test tmp folder for out file')


(opt, args)             = parser.parse_args()
in_dataset              = opt.datasets.split(",")
nfiles_max              = opt.nfiles_max
do_variations           = False
dict_samples_file       = opt.dict_samples_file
hist_folder             = opt.hist_folder
tmpfold                 = opt.tmpfold
do_histos               = True
do_snapshot             = False
if do_variations:
    do_snapshot         = False
remote_subfolder_name   = datetime.now().strftime("%Y%m%d") #20231229
if hist_folder=="":
    print("Please provide a valid hist_folder name")
    sys.exit(1)
folder                  = hist_folder
repohisto               = folder+"plots/"
partsize                = opt.partsize
if partsize > -1:
    # split mode: the histograms are written in a local folder of this part, then copied to <hist_folder>/parts/ with the part number
    tmpfold             = False
    parts_folder        = folder+"parts/"
    repohisto           = f"/tmp/{os.environ.get('USER')}/trig_{opt.datasets.replace(',', '_')}_part{opt.npart}_{os.getpid()}/"
    os.makedirs(parts_folder, exist_ok=True)
    os.makedirs(repohisto, exist_ok=True)


os.makedirs(folder, exist_ok=True)
os.makedirs(repohisto, exist_ok=True)

# check that the output folder is writable, with a test file of this job only: with a common test.txt the condor jobs
# starting together removed each other's file and exited silently (Nov 2026, 9 of 48 jobs of the 2024 trigger SFs)
testfile = repohisto+f"/test_{opt.datasets.replace(',', '_')}_{os.getpid()}.txt"
try:
    with open(testfile, "w") as f:
        f.write("This folder contains the output histograms from the postSelector step.\n")
    os.remove(testfile)
except Exception as e:
    print(f"ERROR: output folder {repohisto} is not writable: {e}")
    sys.exit(1)


hlt_met = "(HLT_PFMET120_PFMHT120_IDTight || HLT_PFMETNoMu120_PFMHTNoMu120_IDTight)"
# hlt_mu  = "(HLT_IsoMu24 || HLT_Mu50)"
hlt_ele = "(HLT_Ele32_WPTight_Gsf || HLT_Ele115_CaloIdVT_GsfTrkIdT || HLT_Photon200)"

regions_def = {
    "orthogonalPreselR_Ntot"     :  hlt_ele + " && PuppiMET_T1_pt_nominal>100 && nTightElectron>0",
    "orthogonalPreselR_Npass"    :  hlt_ele + " && "+ hlt_met +" && PuppiMET_T1_pt_nominal>100 && nTightElectron>0",
    "orthogonalPreselR2_Ntot"    :  hlt_ele + " && PuppiMET_T1_pt_nominal>100 && nTightElectron>0",
    "orthogonalPreselR2_Npass"   :  hlt_ele + " && "+ hlt_met +" && PuppiMET_T1_pt_nominal>100 && MinDelta_phi>0.6 && nTightElectron>0",
    "orthogonalPreselR_CR"       :  hlt_ele + " && "+ hlt_met +" && PuppiMET_T1_pt_nominal>100 && MinDelta_phi>0.6 && nTightElectron==0",
}
print("Regions to book: ")
for r in regions_def.keys():
    print("  "+r)

var = []
var.append(variable(name = "PuppiMET_pt", title= "p_{T}^{miss}(Puppi) [GeV]", nbins = 8, xmin = 100, xmax=800))
var.append(variable(name = "PuppiMET_phi", title= "MET #phi (Puppi) [GeV]", nbins = 6, xmin = -math.pi, xmax=math.pi))
var.append(variable(name = "PuppiMET_T1_pt_nominal", title= "p_{T}^{miss}(Puppi) nominal [GeV]", nbins = 12, xarray = np.array([100, 125, 150, 175, 200, 225, 250, 275, 300, 350, 400, 500, 1000], dtype = 'd')))#,xmin = 100, xmax=800))
var.append(variable(name = "MHT", title= "MHT [GeV]", nbins = 6, xarray = np.array([0, 100, 200, 300, 400, 500, 1000], dtype = 'd')))#,xmin = 100, xmax=800))
var.append(variable(name = "PuppiMET_T1_phi_nominal", title= "Puppi MET #phi nominal", nbins = 6, xmin = -math.pi, xmax=math.pi))
var.append(variable(name = "nJet", title= "# Jet", nbins = 10, xmin = -0.5, xmax=9.5))
var.append(variable(name = "nFatJet", title= "# FatJet", nbins = 5, xmin = -0.5, xmax=4.5))
var.append(variable(name = "LeadingElectronPt_pt", title= "Leading Electron p_{T} [GeV]", nbins = 30, xmin = 0, xmax=300))
var2d = [] 
var2d.append(variable2D(name = "PuppiMET_T1_pt_nominalVsMHT", xname = "PuppiMET_T1_pt_nominal", yname = "MHT", xtitle = " Puppi MET p_{T} [GeV]", ytitle = "MHT [GeV]", nxbins = 12, xarray = np.array([100, 125, 150, 175, 200, 225, 250, 275, 300, 350, 400, 500, 1000], dtype = 'd'),
                            nybins = 6, yarray = np.array([0, 100, 200, 300, 400, 500, 1000], dtype = 'd')))
# trigger efficiency/SF vs MET in bins of the jet variables of the SR splitting (reviewer request, Nov 2026);
# x: same MET binning as the trigger SF; last y bin also contains the overflow (merge_UnOvFlow2D in savehisto2d)
MET_SF_edges = np.array([100, 125, 150, 175, 200, 225, 250, 275, 300, 350, 400, 500, 1000], dtype = 'd')
var2d.append(variable2D(name = "PuppiMET_T1_pt_nominalVsnGoodJet", xname = "PuppiMET_T1_pt_nominal", yname = "nGoodJet", xtitle = "p_{T}^{miss}(Puppi) [GeV]", ytitle = "# AK4 jets",
                            nxbins = 12, xarray = MET_SF_edges, nybins = 5, yarray = np.array([-0.5, 2.5, 3.5, 4.5, 5.5, 6.5], dtype = 'd')))        # <=2, 3, 4, 5, >=6
var2d.append(variable2D(name = "PuppiMET_T1_pt_nominalVsnGoodFatJet", xname = "PuppiMET_T1_pt_nominal", yname = "nGoodFatJet", xtitle = "p_{T}^{miss}(Puppi) [GeV]", ytitle = "# AK8 jets",
                            nxbins = 12, xarray = MET_SF_edges, nybins = 3, yarray = np.array([-0.5, 0.5, 1.5, 2.5], dtype = 'd')))                  # 0, 1, >=2
var2d.append(variable2D(name = "PuppiMET_T1_pt_nominalVsnForwardJet", xname = "PuppiMET_T1_pt_nominal", yname = "nForwardJet", xtitle = "p_{T}^{miss}(Puppi) [GeV]", ytitle = "# forward jets",
                            nxbins = 12, xarray = MET_SF_edges, nybins = 2, yarray = np.array([-0.5, 0.5, 1.5], dtype = 'd')))                       # 0, >=1
var2d.append(variable2D(name = "PuppiMET_T1_pt_nominalVsLeadingJetPt_abseta", xname = "PuppiMET_T1_pt_nominal", yname = "LeadingJetPt_abseta", xtitle = "p_{T}^{miss}(Puppi) [GeV]", ytitle = "Leading jet |#eta|",
                            nxbins = 12, xarray = MET_SF_edges, nybins = 5, yarray = np.array([0, 0.8, 1.5, 2.4, 3.0, 4.7], dtype = 'd')))

print("Variables for histograms :")
print([v._name for v in var])

#### LOAD samples.py ####
with open(dict_samples_file, "rb") as sample_file:
    samples = json.load(sample_file)


datasets = []
for in_d in in_dataset:
    if not in_d in sample_dict.keys():
        print("Check the in_dataset string... ", sample_dict.keys())
    else : 
        datasets.append(sample_dict[in_d])
print("Datasets to process : ", [d.label for d in datasets])

text_file = open(WorkDir+"/../postselection/postselection.h", "r")
data = text_file.read()
def my_initialization_function():
    print(ROOT.gInterpreter.ProcessLine(".O"))
    ROOT.gInterpreter.Declare('{}'.format(data))
    print("end of initialization")
my_initialization_function()

chain                       = {}
ntot_events                 = {}
tchains                     = {}
for d in datasets:
    if hasattr(d, "components"):
        samples_list        = d.components
    else:
        samples_list        = [d]
    chain[d.label]          = {}
    ntot_events[d.label]    = {}
    tchains[d.label]        = {}
    for s in samples_list:
        nfiles              = nfiles_max
        nstart, nend        = (opt.firstfile, opt.firstfile + partsize) if partsize > -1 else (0, nfiles)
        chain[d.label][s.label] = samples[d.label][s.label]['strings'][nstart:nend]
        if not "Data" in s.label and partsize > -1:
            # split mode: every part normalized to the total weight of ALL the files of the sample (the parts are summed)
            ntot_events[d.label][s.label] = np.sum(samples[d.label][s.label]['ntot'])
        elif not "Data" in s.label:
            ntot_events[d.label][s.label] = np.sum(samples[d.label][s.label]['ntot'][:nfiles])
        else:
            ntot_events[d.label][s.label] = None
        print("Dataset : "+s.label)
        print("# of files to process : ", nfiles)
        if len(chain[d.label][s.label])>1:
            print("files strings :\n  {}\n  {}\n  ... \n  {}\n  {}".format(chain[d.label][s.label][0], chain[d.label][s.label][1], chain[d.label][s.label][-2], chain[d.label][s.label][-1]))
        else:
            print("files strings :\n  {}".format(chain[d.label][s.label][0]))
        print("# of total events in the files to process (MC only, if Data the number is None): ", ntot_events[d.label][s.label])

        #### tchain def
        tchains[d.label][s.label] = ROOT.TChain("Events")
        for i, f in enumerate(chain[d.label][s.label]):
            try:
                TFile = ROOT.TFile.Open(f)
                tchains[d.label][s.label].Add(f)
            except:
                print("Could not add file: ", f)
                if partsize > -1:
                    # split mode: the normalization assumes all the files, so a missing file stops the part (resubmitted with -m r)
                    print("ERROR: split mode, file not readable: interrupting the part")
                    sys.exit(1)
                if ntot_events[d.label][s.label] is not None:       # None for Data
                    ntot_events[d.label][s.label] -= samples[d.label][s.label]['ntot'][nstart+i]
                continue
        print("Number of events in the TChain: ", tchains[d.label][s.label].GetEntries())
        print("Number of total events in the TChain (MC only, if Data the number is None): ", ntot_events[d.label][s.label])

################### preselection ###############
def preselection(df, btagAlg, year, EE):
    if year in [2022,2023]:
        df = df.Define("Jet_passJetIdTight",            "Jet_passJetIdTight(Jet_eta, Jet_jetId, Jet_neHEF, Jet_neEmEF)")\
               .Define("Jet_passJetIdTightLepVeto",     "Jet_passJetIdTightLepVeto(Jet_eta, Jet_passJetIdTight, Jet_muEF, Jet_chEmEF)")\
               .Redefine("Jet_jetId",                   "ROOT::VecOps::RVec<int>(Jet_passJetIdTight) * 2 + ROOT::VecOps::RVec<int>(Jet_passJetIdTightLepVeto) * 4") # https://twiki.cern.ch/twiki/bin/view/CMS/JetID13p6TeV
    elif year in [2024]:
        df = df

    # leptons: ID, isolation, pt, eta only (no DeltaR from jets)
    df = df.Define("nTightElectron",                    "nTightElectron(Electron_pt, Electron_eta, Electron_cutBased)")\
           .Define("TightElectron_idx",                 "TightElectron_idx(Electron_pt, Electron_eta, Electron_cutBased)")\
           .Define("nLooseElectron",                    "nLooseElectron(Electron_pt, Electron_eta, Electron_cutBased)")\
           .Define("LooseElectron_idx",                 "LooseElectron_idx(Electron_pt, Electron_eta, Electron_cutBased)")\
           .Define("nVetoElectron",                     "nVetoElectron(Electron_pt, Electron_cutBased, Electron_eta)")\
           .Define("VetoElectron_idx",                  "VetoElectron_idx(Electron_pt, Electron_cutBased, Electron_eta)")
    df = df.Define("nTightMuon",                        "nTightMuon(Muon_pt, Muon_eta, Muon_tightId, Muon_pfIsoId)")\
           .Define("TightMuon_idx",                     "TightMuon_idx(Muon_pt, Muon_eta, Muon_tightId, Muon_pfIsoId)")\
           .Define("nLooseMuon",                        "nLooseMuon(Muon_pt, Muon_eta, Muon_looseId, Muon_pfIsoId)")\
           .Define("LooseMuon_idx",                     "LooseMuon_idx(Muon_pt, Muon_eta, Muon_looseId, Muon_pfIsoId)")\
           .Define("nVetoMuon",                         "nVetoMuon(Muon_pt, Muon_eta, Muon_looseId, Muon_pfIsoId)")\
           .Define("VetoMuon_idx",                      "VetoMuon_idx(Muon_pt, Muon_eta, Muon_looseId, Muon_pfIsoId)")

    # jets: jetId==6, pt>30, |eta|<2.4, and DeltaR>=0.4 from every veto electron and veto muon
    df = df.Define("GoodJet_idx",                       "CleanGoodJets_fromVetoLeptons(GetGoodJet(Jet_pt_nominal, Jet_eta, Jet_jetId), Jet_eta, Jet_phi, VetoElectron_idx, Electron_eta, Electron_phi, VetoMuon_idx, Muon_eta, Muon_phi, 0.4)")
    df = df.Define("nGoodJet",                          "GoodJet_idx.size()")
    df = df.Define("GoodFatJet_idx",                    "GetGoodFatJet(FatJet_pt_nominal, FatJet_eta, FatJet_jetId)") # richiesto jetId==6
    df = df.Define("nGoodFatJet",                       "GoodFatJet_idx.size()")
    df = df.Filter("nGoodJet>2 || nGoodFatJet>0 ",      "jet presel")

    df = df.Redefine("MinDelta_phi",                    "min_DeltaPhi(PuppiMET_T1_phi_nominal, Jet_phi, GoodJet_idx)")
    df = df.Define("Lepton_flavour",                    "Lepton_flavour(nTightElectron, nTightMuon)").Define("Lep_pt", "Lepton_var(Lepton_flavour, Electron_pt, TightElectron_idx, Muon_pt, TightMuon_idx)").Define("Lep_phi", "Lepton_var(Lepton_flavour, Electron_phi, TightElectron_idx, Muon_phi, TightMuon_idx)")
    df = df.Define("MT",                                "sqrt(2 * Lep_pt * PuppiMET_T1_pt_nominal * (1 - cos(Lep_phi - PuppiMET_T1_phi_nominal)))")
    df = df.Define("MHT", "MHT(GoodJet_idx, Jet_pt_nominal, Jet_phi, Jet_eta, Jet_mass_nominal)")
    
    df = df.Define("LeadingJetPt_idx",                  "GetLeadingPtJet(Jet_pt_nominal)")\
           .Define("LeadingJetPt_pt",                   "GetLeadingJetVar(LeadingJetPt_idx, Jet_pt_nominal)")\
           .Define("LeadingJetPt_eta",                  "GetLeadingJetVar(LeadingJetPt_idx, Jet_eta)")\
           .Define("LeadingJetPt_phi",                  "GetLeadingJetVar(LeadingJetPt_idx, Jet_phi)")\
           .Define("LeadingJetPt_mass",                 "GetLeadingJetVar(LeadingJetPt_idx, Jet_mass_nominal)")\
           .Define("LeadingJetPt_abseta",               "abs(LeadingJetPt_eta)")
    df = df.Define("LeadingFatJetPt_idx",               "GetLeadingPtJet(FatJet_pt_nominal)")\
           .Define("LeadingFatJetPt_pt",                "GetLeadingJetVar(LeadingFatJetPt_idx, FatJet_pt_nominal)")\
           .Define("LeadingFatJetPt_eta",               "GetLeadingJetVar(LeadingFatJetPt_idx, FatJet_eta)")\
           .Define("LeadingFatJetPt_phi",               "GetLeadingJetVar(LeadingFatJetPt_idx, FatJet_phi)")\
           .Define("LeadingFatJetPt_mass",              "GetLeadingJetVar(LeadingFatJetPt_idx, FatJet_mass_nominal)")\
           .Define("LeadingFatJetPt_msoftdrop",         "GetLeadingJetVar(LeadingFatJetPt_idx, FatJet_msoftdrop_nominal)")
    df = df.Define("LeadingMuonPt_idx",                 "GetLeadingPtLep(Muon_pt, Muon_eta, Muon_looseId)")\
           .Define("LeadingMuonPt_pt",                  "GetLeadingJetVar(LeadingMuonPt_idx, Muon_pt)")\
           .Define("LeadingMuonPt_eta",                 "GetLeadingJetVar(LeadingMuonPt_idx, Muon_eta)")\
           .Define("LeadingMuonPt_phi",                 "GetLeadingJetVar(LeadingMuonPt_idx, Muon_phi)")\
           .Define("LeadingElectronPt_idx",             "GetLeadingPtLep(Electron_pt, Electron_eta, Electron_cutBased)")\
           .Define("LeadingElectronPt_pt",              "GetLeadingJetVar(LeadingElectronPt_idx, Electron_pt)")\
           .Define("LeadingElectronPt_eta",             "GetLeadingJetVar(LeadingElectronPt_idx, Electron_eta)")\
           .Define("LeadingElectronPt_phi",             "GetLeadingJetVar(LeadingElectronPt_idx, Electron_phi)")
    
    df = df.Define("nForwardJet", "nForwardJet(Jet_pt_nominal, Jet_jetId, Jet_eta)")
    # df = df.Define("JetBTag_idx", "GetJetBTag(GoodJet_idx, "+bTagAlg+","+str(year)+","+str(EE)+")")\
    #             .Define("nJetBtag", "static_cast<int>(JetBTag_idx.size());")
    
    return df

############### trigger selection #####################
def trigger_filter(df, data, isMC):
    hlt_met = "(HLT_PFMET120_PFMHT120_IDTight || HLT_PFMETNoMu120_PFMHTNoMu120_IDTight)"
    # hlt_mu  = "(HLT_IsoMu24 || HLT_Mu50)"
    hlt_ele = "(HLT_Ele32_WPTight_Gsf || HLT_Ele115_CaloIdVT_GsfTrkIdT || HLT_Photon200)"
    df_trig = df.Filter(hlt_met+" || "+hlt_ele, "trigger")
    return df_trig

def bookhisto(df, regions_def, var):
    h_ = {}
    for reg in regions_def.keys():
        h_[reg] = {}
        for v in var:
            if "SFbtag" in v._name: continue

            if v._MConly and not sampleflag: 
                continue
            else:
                if regions_def[reg] == "":
                    if v._xarray is None:
                        h_[reg][v._name]= df.Histo1D((v._name+"_"+reg," ;"+v._title+"", v._nbins, v._xmin, v._xmax), v._name, "w_nominal")
                    else:
                        h_[reg][v._name]= df.Histo1D((v._name+"_"+reg," ;"+v._title+"", v._nbins, v._xarray), v._name, "w_nominal")
                else:
                    if v._xarray is None:
                        # print(v._name, reg, regions_def[reg])
                        h_[reg][v._name]= df.Filter(regions_def[reg]).Histo1D((v._name+"_"+reg," ;"+v._title+"", v._nbins, v._xmin, v._xmax), v._name, "w_nominal")
                    else:
                        h_[reg][v._name]= df.Filter(regions_def[reg]).Histo1D((v._name+"_"+reg," ;"+v._title+"", v._nbins, v._xarray), v._name, "w_nominal")                    
    
    return h_

def savehisto(d, h, regions_def, var, isMC):
    histo = {reg: {v._name: ROOT.TH1D(v._name+"_"+reg," ;"+v._title+"", v._nbins, v._xmin, v._xmax) if v._xarray is None else ROOT.TH1D(v._name+"_"+reg," ;"+v._title+"", v._nbins, v._xarray) for v in var} for reg in regions_def.keys()}
    isMC=True
    if "Data" in d.label: isMC = False
    if hasattr(d, "components"):
        s_list = d.components
    else:
        s_list = [d]
    
    for s in s_list:
        if tmpfold:
            repohisto_tmp = "/tmp/"+username+"/"
            if not os.path.exists(repohisto_tmp):
                os.makedirs(repohisto_tmp)
            repohisto_tmp = "/tmp/"+username+"/"+s.label+"/"
            if not os.path.exists(repohisto_tmp):
                os.makedirs(repohisto_tmp)
            outfile = ROOT.TFile.Open(repohisto_tmp+s.label+'.root', "RECREATE")
        else:
            outfile = ROOT.TFile.Open(repohisto+s.label+'.root', "RECREATE")
        for reg in regions_def.keys():
            for v in var:
                if "SFbtag" in v._name: continue
                if v._MConly and not isMC:
                    continue
                else:
                    histo[reg][v._name] = h[d.label][s.label][reg][v._name].GetValue()
                    if isMC:
                        histo[reg][v._name].Scale(s.sigma*10**3/ntot_events[d.label][s.label])
                    outfile.cd()
                    histo[reg][v._name].Write()
        outfile.Close()


t0 = datetime.now()
print("starting loop on datasets: ",[d.label for d in datasets])
print("Local time :", t0)

h = {}
h_2D = {}
for d in datasets:
    if hasattr(d, "components"):
        s_list = d.components
    else:
        s_list = [d]

    if 'Data' in d.label : sampleflag = 0
    else: sampleflag = 1
    h[d.label] = {}
    h_2D[d.label] = {}
    for s in s_list:
        if os.path.exists(repohisto+s.label+'.root'):
            os.remove(repohisto+s.label+'.root')
        print("Processing dataset: ", s.label)
        #------------------------------------------------------------------------------
        ############# Fixing variables for 2018-2022-2023 #############################
        #------------------------------------------------------------------------------
        if s.year == 2018:
            bTagAlg = "Jet_btagDeepB"
        elif s.year in [2022,2023]:
            bTagAlg = "Jet_btagPNetB"
        elif s.year in [2024]:
            bTagAlg = "Jet_btagUParTAK4B"

        if hasattr(s,"EE"):
            EE = s.EE
        else:
            EE = 0
        #-------------------------------------------------------------------------
        #########################  DF initialization #############################
        #-------------------------------------------------------------------------
        
        print("Initializing DataFrame for "+ s.label +" chain len = ", len(chain[d.label][s.label]))
        if len(chain[d.label][s.label])==1:
            print(chain[d.label][s.label])
        df = ROOT.RDataFrame(tchains[d.label][s.label])        
        
        df_ismc         = df.Define("isMC", "isMC("+str(sampleflag)+")")
        df_year         = df_ismc.Define("year", str(s.year))
        df_hemveto      = df_year.Define("HEMVeto", "hemveto(Jet_eta, Jet_phi, Electron_eta, Electron_phi)")
        df_hemveto      = df_hemveto.Filter("(isMC || (year != 2018) || (HEMVeto || run<319077.))")
        df_hlt          = trigger_filter(df_hemveto, s.label, sampleflag)

        if "ZJets" in s.label: 
            df_hlt = df_hlt.Define("w_nominal", "nloewcorrectionZ(1., GenPart_pdgId, GenPart_pt, GenPart_statusFlags)")
            # df_hlt = df_hlt.Define("w_nominal", "1")                                                                                             # no nloewcorrection
        elif "WJets" in s.label:
            df_hlt = df_hlt.Define("w_nominal", "nloewcorrectionW(1., GenPart_pdgId, GenPart_pt, GenPart_statusFlags)")
            # df_hlt = df_hlt.Define("w_nominal", "1")                                                                                             # no nloewcorrection
        else:
            df_hlt = df_hlt.Define("w_nominal", "1")
        
        if sampleflag:
            if s.year in [2022,2023]:
                df_hlt                  = df_hlt
            elif s.year in [2024]:
                df_hlt                  = df_hlt.Define("SFbtag_nominal",   "1.0f")

        if sampleflag:
            df_wnom = df_hlt.Redefine('w_nominal', 'w_nominal*puWeight*SFbtag_nominal*(LHEWeight_originalXWGTUP/abs(LHEWeight_originalXWGTUP))') # AllWeights
        else:
            df_wnom = df_hlt.Redefine('w_nominal', '1')


        df_presel       = preselection(df_wnom, bTagAlg, s.year, EE)
        
        
        if do_snapshot:
            opts = ROOT.RDF.RSnapshotOptions()
            opts.fLazy = True
            if distributed: fold = "./"
            else: fold = folder
            snapshot_df = df_presel.Snapshot("events_nominal", fold+"snap_"+s.label+".root", branches, opts)
            # print("./"+s.label+".root")
        if do_histos:
            if len(var) != 0 :
                h[d.label][s.label] = bookhisto(df_presel, regions_def, var)
            if len(var2d) != 0 :
                h_2D[d.label][s.label] = bookhisto2D(df_presel, regions_def, var2d, "w_nominal")


if do_histos:
    print("All histos booked !")
    for d in datasets:
        if len(var):
            savehisto(d, h, regions_def, var, sampleflag)
        if len(var2d) != 0 :
            savehisto2d(d, h_2D, regions_def, var2d, repohisto, ntot_events)
        print(d.label + " histos saved")
if do_snapshot:
    snapshot_df.GetValue()
    if distributed: 
        client.run(transfer_to_tier)
        print("Snapshots saved and trasfered to tier")
    print("Sanpshot done!")
if partsize > -1 and do_histos:
    # split mode: <sample>.root and <sample>_2D.root of the local folder -> <hist_folder>/parts/<sample>_part<N>[_2D].root
    for d in datasets:
        for s in (d.components if hasattr(d, "components") else [d]):
            for suffix in ["", "_2D"]:
                src = repohisto+s.label+suffix+".root"
                if not os.path.exists(src):
                    continue
                dst = parts_folder+s.label+f"_part{opt.npart}"+suffix+".root"
                shutil.copy(src, dst)
                if os.path.getsize(dst) != os.path.getsize(src):
                    print(f"ERROR: copy of {src} to {dst} incomplete")
                    sys.exit(1)
                print(f"part saved: {dst}")
    shutil.rmtree(repohisto, ignore_errors=True)
t1 = datetime.now()
print("Job finished in: ", t1-t0)