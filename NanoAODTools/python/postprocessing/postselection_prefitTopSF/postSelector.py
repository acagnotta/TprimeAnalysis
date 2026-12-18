import ROOT
# ROOT.EnableImplicitMT()
ROOT.gStyle.SetOptStat(0)
import sys
import os
import optparse
import json
import numpy as np
import math
import shutil
from datetime import datetime
import importlib.util
from PhysicsTools.NanoAODTools.postprocessing.samples.samples import *
from PhysicsTools.NanoAODTools.postprocessing.postselection.utils.bookhisto import bookhisto           # same booking/saving functions as step 2 (postselection/utils/)
from PhysicsTools.NanoAODTools.postprocessing.postselection.utils.bookhisto2D import bookhisto2D
from PhysicsTools.NanoAODTools.postprocessing.postselection.utils.savehisto import savehisto
from PhysicsTools.NanoAODTools.postprocessing.postselection.utils.savehisto2d import savehisto2d
# from PhysicsTools.NanoAODTools.postprocessing.variables import *
sys.path.append('../')

username = str(os.environ.get('USER'))
inituser = str(os.environ.get('USER')[0])
uid      = int(os.getuid())
WorkDir  = os.environ["PWD"]

usage                   = 'python3 postSelector.py -d <datasets> --dict_samples_file <dict_samples_file> --hist_folder <hist_folder> --nfiles_max <nfiles_max> --noSFbtag --syst'
parser                  = optparse.OptionParser(usage)
parser.add_option('-d', '--datasets',           dest='datasets',            type=str,               default="QCD_2023",                             help='Datasets to process, in the form: QCD_2023,TT_2023...')
parser.add_option(      '--dict_samples_file',  dest='dict_samples_file',   type=str,               default="../samples/dict_samples_2023.json",    help='Path to the JSON file containing the sample definitions')
parser.add_option(      '--hist_folder',        dest='hist_folder',         type=str,               default="",                                     help='Folder where to save the histograms')
parser.add_option(      '--varfile',            dest='varfile',             type=str,               default="../variables_TopSF_Mixed.py",          help='Path to the variable file, e.g. ../variables_TopSF_Resolved.py, ../variables_TopSF_Mixed.py, ../variables_TopSF_Merged.py')
parser.add_option(      '--syst',              dest='syst',                action='store_true',    default=False,                                  help='calculate jerc')
parser.add_option(      '--nfiles_max',         dest='nfiles_max',          type=int,               default=1,                                      help='Max number of files to process per sample')
parser.add_option(      '--noTopPtWeight',      dest='noTopPtWeight',       action='store_true',    default=False,                                  help='remove top pt weight')
parser.add_option(      '--noSFbtag',           dest='noSFbtag',            action='store_true',    default=False,                                  help='remove b tag SF')
parser.add_option(      '--noRBTag',            dest='noRBTag',             action='store_true',    default=False,                                  help='remove the normalization r of the 2022/2023 shape b-tag SF (rBTag); always removed together with SFbtag')
parser.add_option(      '--noPuWeight',         dest='noPuWeight',          action='store_true',    default=False,                                  help='remove PU weight')
parser.add_option(      '--tmpfold',            dest='tmpfold',             action='store_true',    default=False,                                  help='test tmp folder for out file')
parser.add_option(      '--partsize',       dest='partsize',        type=int,    default=-1,                                  help='number of files to run for a given portion To use if you are doing the a-priori splitting option, together with firstfile  ')
parser.add_option(      '--firstfile',       dest='firstfile',        type=int,    default=0,                                  help='fist file to run in the dataset, to use together with partsize')
parser.add_option(      '--npart',       dest='npart',        type=int,    default=1,                                  help='part number of the dataset for the outfile, to use together with partsize')


(opt, args)             = parser.parse_args()
in_dataset              = opt.datasets.split(",")
varfile                 = opt.varfile
nfiles_max              = opt.nfiles_max
do_variations           = opt.syst
noTopPtWeight           = opt.noTopPtWeight
noSFbtag                = opt.noSFbtag
noRBTag                 = opt.noRBTag or opt.noSFbtag      # r normalizes SFbtag: without SFbtag no r
noPuWeight              = opt.noPuWeight
dict_samples_file       = opt.dict_samples_file
hist_folder             = opt.hist_folder
tmpfold                 = opt.tmpfold
do_histos               = True
do_snapshot             = False
if do_variations:
    do_snapshot         = False
remote_subfolder_name   = datetime.now().strftime("%Y%m%d") #20231229
muonSF_dict_file        = "muonSF_dict.json" # path to the json file containing the muon SF json path for different eras, to be used in the GetMuonSF function in postselection.h
#### LOAD Muon SF json file path ####
with open(muonSF_dict_file, "r") as muonSF_file:
    muonSF_dict         = json.load(muonSF_file)

partsize=opt.partsize
firstfile=opt.firstfile
npart=opt.npart

partname="" if partsize==-1 else "_part"+str(npart)

if do_variations == True:
    variations          = ["nominal", "pu", "jer", "jesTotal", "pdf_total", "QCDScale", "ISR", "FSR"]
else :
    variations          = ["nominal"]

remote_folder_name      = "Snapshots"
if hist_folder=="":
    print("Please provide a valid hist_folder name")
    sys.exit(1)
folder                  = hist_folder
repohisto               = folder+"plots/"

os.makedirs(repohisto, exist_ok=True)      # exist_ok: many condor jobs start at the same time and create the same folder

#This does occasionally create problems, removed it
#try:
#    f = open(repohisto+"/test.txt", "w")
#    f.write("This folder contains the output histograms from the postSelector step.\n")
#    f.close()
#    os.remove(repohisto+"/test.txt")
#except:
#    sys.exit(1)


branches = {
            # "PuppiMET_T1_pt_nominal", "PuppiMET_T1_phi_nominal", "MHT", 
            # "Top_mass", "Top_pt", "Top_score",
            # "nTightMuon", "TightMuon_idx", "nLooseMuon", "LooseMuon_idx", "Muon_pt", "Muon_eta", "Muon_phi", "Muon_tightId", "Muon_pfIsoId",
            # "nJetBtagLoose", "nJetBtagMedium", "nJetBtagTight", "JetBTagLoose_idx", "JetBTagMedium_idx", "JetBTagTight_idx",
            # "nGoodJet", "GoodJet_idx", "nGoodFatJet", "GoodFatJet_idx",
            # "MT", "MT_T",
            # "GenPart_pdgId", "GenPart_genPartIdxMother", "GenPart_genPartIdxMother_prompt", "GenPart_statusFlags", "GenPart_pt",
            # "nTopGenHadr", "nTopGenLep", "w_topPt",
            # "TopGenTopPart_pt", "TopGenTopPart_eta", "TopGenTopPart_phi", "TopGenTopPart_mass",
            # "TopGenLep_idx", "TopGenLep_pt", "TopGenLep_eta", "TopGenLep_phi", "TopGenLep_mass",
            # "dR_bJet_GoodMuon", "bidx_bJet_GoodMuon", "midx_bJet_GoodMuon", "bJet_TopLep_idx", "mu_TopLep_idx"
            # "dR_muTopLep_bJetTopLep", "dPhi_muTopLep_MET", "dPhi_bJetTopLep_MET",
            "MT_W", # "MT_lb", "MT_toplep",
            "TopLep_mass", "TopLep_pt" , "TopLep_mtw" , "TopLep_eta" , "TopLep_phi",
           }

#### LOAD TopTagging_WorkingPoints.json ####
with open(WorkDir+"/../postselection/TopTagging_WorkingPoints.json", "r") as json_file:
    TopTagging_WorkingPoints = json.load(json_file)


#### b-tag SF files, as in step 2 (postselection/postSelector.py) ####
rBTag_CorrLibFilePath           = WorkDir+"/../postselection/BTagSF-normalization/rBTag.json"   # normalization r of the 2022/2023 shape b-tag SF (make_rBTag_corrlib.py), used in GetRBTag
rBTag_eras                      = [c["key"] for c in json.load(open(rBTag_CorrLibFilePath))["corrections"][0]["data"]["content"]] if os.path.exists(rBTag_CorrLibFilePath) else []
BTV_CorrLibFilePath_dict        = {
                                "2024":             "/cvmfs/cms-griddata.cern.ch/cat/metadata/BTV/Run3-24CDEReprocessingFGHIPrompt-Summer24-NanoAODv15/2026-10-20/btagging.json.gz",
                            }
BTagEff_CorrLibFilePath_dict    = {
                                "2024":             WorkDir+"/../BTagEfficiency/BTagEfficiency_2024.json",
                            }

#### LOAD utils/postselection.h ####
text_file = open(WorkDir+"/../postselection/postselection.h", "r")
data      = text_file.read()
def my_initialization_function():
    print(ROOT.gInterpreter.ProcessLine(".O"))
    ROOT.gInterpreter.Declare('{}'.format(data))
    print("end of initialization")
my_initialization_function()

#### LOAD samples.py ####
with open(dict_samples_file, "rb") as sample_file:
    samples = json.load(sample_file)

#### LOAD variables.py ####
variables_path  = os.path.abspath(varfile)
print(f"Loading variables and regions from {variables_path}")
spec            = importlib.util.spec_from_file_location("variables", variables_path)
variables       = importlib.util.module_from_spec(spec)
spec.loader.exec_module(variables)





if do_histos:
    print("You are producing histograms")
    print("local folder histos: {}".format(folder))
if do_snapshot:
    print("You are producing snapshot")
if do_snapshot and remote_subfolder_name == datetime.now().strftime("%Y%m%d"): 
    print("You are naming the tier subfolder using the current day \n")
    print("Snapshots folder name : ~/{}/{}/{}".format(username,remote_folder_name, remote_subfolder_name))
elif do_snapshot:
    print("You are saving snapshots in local")
    print("folder name : " + folder)








cut         = variables.requirements  # ---> see varfile
regions_def = variables.regions       # ---> see varfile
var         = variables.vars          # ---> see varfile
var2d       = variables.vars2D        # ---> see varfile

print("Regions to book: ")
for r in regions_def.keys():
    print("  "+r)
print("Variables for histograms :")
print([v._name for v in var])

datasets = []
for in_d in in_dataset:
    if not in_d in sample_dict.keys():
        print("Check the in_dataset string... ", sample_dict.keys())
    else: 
        print("Dataset is ", in_d, "sample is ", sample_dict[in_d])
        datasets.append(sample_dict[in_d])
print("Datasets to process: ", [d.label for d in datasets])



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
        totfiles = (len(samples[d.label][s.label]['strings']))
        nfiles = min(nfiles_max,totfiles)
        nstart=0
        nend= nfiles_max
        if(partsize>-1):
            nstart=firstfile 
            nend=firstfile+partsize
            print(" firstfile n ",nstart," lastfile n ",nend)
        for i, string in enumerate(samples[d.label][s.label]['strings']):
            # samples[d.label][s.label]['strings'][i] = string.replace("root://cms-xrd-global.cern.ch/", "davs://stwebdav.pi.infn.it:8443/cms/") # root://stormgf2.pi.infn.it/
            samples[d.label][s.label]['strings'][i] = string.replace("root://cms-xrd-global.cern.ch/", "root://xrootd-cms.infn.it/") # root://stormgf2.pi.infn.it/
        chain[d.label][s.label] = samples[d.label][s.label]['strings'][nstart:nend]
        if not "Data" in s.label:
            if (partsize>-1):
                # part method: every part is normalized to the total weight of ALL the files of the sample,
                # assuming all the parts will be summed together (-m h of postSelector_submitter_large.py)
                ntot_events[d.label][s.label] = np.sum(samples[d.label][s.label]['ntot'][0:totfiles])
            else:
                # no parts: the output is used alone, so it is normalized to the total weight of the files actually processed
                # (the first nfiles_max files; all of them when nfiles_max >= number of files, as in the submitters)
                ntot_events[d.label][s.label] = np.sum(samples[d.label][s.label]['ntot'][nstart:nend])
        else:
            ntot_events[d.label][s.label] = None
        print("Dataset : "+s.label)
        print("# of files to process : ", len(chain[d.label][s.label]))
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
                if ntot_events[d.label][s.label] is not None:       # None for Data
                    ntot_events[d.label][s.label] -= samples[d.label][s.label]['ntot'][nstart+i]       # i counts from the first file of the part
                print("Could not add file: ", f)
                if (partsize>=-1):
                    print("Since using the part method we are interrupting the job with an ERROR")
                    sys.exit(1)
                continue
        print("Number of events in the TChain: ", tchains[d.label][s.label].GetEntries())
        print("Number of total events in the TChain (MC only, if Data the number is None): ", ntot_events[d.label][s.label])


################### utils ###################
def cut_string(cut):
    return cut.replace(" ", "").replace("&&","_").replace(">","_g_").replace(".","_").replace("==","_e_")

################### GenTopLep ################
def GenTopLep(df):
    df = df.Define("nTopGenLep",        "countTopGenLep(GenPart_pdgId, GenPart_genPartIdxMother, GenPart_genPartIdxMother_prompt, GenPart_statusFlags)")\
           .Define("TopGenLep_idx",     "TopGenLep_genPartIdx(GenPart_pdgId, GenPart_genPartIdxMother, GenPart_genPartIdxMother_prompt, GenPart_statusFlags)")\
           .Define("TopGenLep_pt",      "TopGenLep_var(TopGenLep_idx, GenPart_pt)")\
           .Define("TopGenLep_eta",     "TopGenLep_var(TopGenLep_idx, GenPart_eta)")\
           .Define("TopGenLep_phi",     "TopGenLep_var(TopGenLep_idx, GenPart_phi)")\
           .Define("TopGenLep_mass",    "TopGenLep_var(TopGenLep_idx, GenPart_mass)")

    return df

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
    df = df.Define("nGoodJet",                          "nGoodJet(GoodJet_idx)")
    df = df.Define("GoodFatJet_idx",                    "GetGoodFatJet(FatJet_pt_nominal, FatJet_eta, FatJet_jetId)") # richiesto jetId==6
    df = df.Define("nGoodFatJet",                       "GoodFatJet_idx.size()")
    df = df.Filter("nGoodJet>2 || nGoodFatJet>0",       "jet presel")

    df = df.Redefine("MinDelta_phi",                    "min_DeltaPhi(PuppiMET_T1_phi_nominal, Jet_phi, GoodJet_idx)")
    df = df.Define("Lepton_flavour",                    "Lepton_flavour(nTightElectron, nTightMuon)").Define("Lep_pt", "Lepton_var(Lepton_flavour, Electron_pt, TightElectron_idx, Muon_pt, TightMuon_idx)").Define("Lep_phi", "Lepton_var(Lepton_flavour, Electron_phi, TightElectron_idx, Muon_phi, TightMuon_idx)")
    df = df.Define("MT",                                "TransverseMass_part1part2(Lep_pt, Lep_phi, PuppiMET_T1_pt_nominal, PuppiMET_T1_phi_nominal)")

    df = df.Define("LeadingJetPt_idx", "GetLeadingPtJet(Jet_pt_nominal)")
    df = df.Define("LeadingJetPt_pt", "GetLeadingJetVar(LeadingJetPt_idx, Jet_pt_nominal)")
    df = df.Define("LeadingJetPt_eta", "GetLeadingJetVar(LeadingJetPt_idx, Jet_eta)")
    df = df.Define("LeadingJetPt_phi", "GetLeadingJetVar(LeadingJetPt_idx, Jet_phi)")
    df = df.Define("LeadingJetPt_mass", "GetLeadingJetVar(LeadingJetPt_idx, Jet_mass_nominal)")
    df = df.Define("LeadingFatJetPt_idx", "GetLeadingPtJet(FatJet_pt_nominal)")
    df = df.Define("LeadingFatJetPt_pt", "GetLeadingJetVar(LeadingFatJetPt_idx, FatJet_pt_nominal)")
    df = df.Define("LeadingFatJetPt_eta", "GetLeadingJetVar(LeadingFatJetPt_idx, FatJet_eta)")
    df = df.Define("LeadingFatJetPt_phi", "GetLeadingJetVar(LeadingFatJetPt_idx, FatJet_phi)")
    df = df.Define("LeadingFatJetPt_mass", "GetLeadingJetVar(LeadingFatJetPt_idx, FatJet_mass_nominal)")
    df = df.Define("LeadingFatJetPt_msoftdrop", "GetLeadingJetVar(LeadingFatJetPt_idx, FatJet_msoftdrop_nominal)")
    df = df.Define("LeadingMuonPt_idx", "GetLeadingPtLep(Muon_pt, Muon_eta, Muon_looseId)")
    df = df.Define("LeadingMuonPt_pt", "GetLeadingJetVar(LeadingMuonPt_idx, Muon_pt)")
    df = df.Define("LeadingMuonPt_eta", "GetLeadingJetVar(LeadingMuonPt_idx, Muon_eta)")
    df = df.Define("LeadingMuonPt_phi", "GetLeadingJetVar(LeadingMuonPt_idx, Muon_phi)")
    df = df.Define("LeadingElectronPt_idx", "GetLeadingPtLep(Electron_pt, Electron_eta, Electron_cutBased)")
    df = df.Define("LeadingElectronPt_pt", "GetLeadingJetVar(LeadingElectronPt_idx, Electron_pt)")
    df = df.Define("LeadingElectronPt_eta", "GetLeadingJetVar(LeadingElectronPt_idx, Electron_eta)")
    df = df.Define("LeadingElectronPt_phi", "GetLeadingJetVar(LeadingElectronPt_idx, Electron_phi)")
    
    df = df.Define("nForwardJet", "nForwardJet(Jet_pt_nominal, Jet_jetId, Jet_eta)") #richiesto jetId==6
    df = df.Define("MHT","MHT(GoodJet_idx, Jet_pt_nominal, Jet_phi, Jet_eta, Jet_mass_nominal)")
    df = df.Define("JetBTagLoose_idx",      "GetJetBTag(GoodJet_idx, "+bTagAlg+","+str(year)+","+str(EE)+", 0)")\
           .Define("nJetBtagLoose",         "static_cast<int>(JetBTagLoose_idx.size());")\
           .Define("JetBTagMedium_idx",     "GetJetBTag(GoodJet_idx, "+bTagAlg+","+str(year)+","+str(EE)+", 1)")\
           .Define("nJetBtagMedium",        "static_cast<int>(JetBTagMedium_idx.size());")\
           .Define("JetBTagTight_idx",      "GetJetBTag(GoodJet_idx, "+bTagAlg+","+str(year)+","+str(EE)+", 2)")\
           .Define("nJetBtagTight",         "static_cast<int>(JetBTagTight_idx.size());")

    df = df.Redefine("PuppiMET_T1_pt_nominal", "PuppiMET_T1_pt_nominal_vec[0]")\
                .Redefine("PuppiMET_T1_phi_nominal", "PuppiMET_T1_phi_nominal_vec[0]")
    
    return df

############### trigger selection #####################
# def trigger_filter(df, data, isMC):
#     hlt_met = "(HLT_PFMET120_PFMHT120_IDTight || HLT_PFMETNoMu120_PFMHTNoMu120_IDTight)"
#     df_trig = df.Filter(hlt_met, "triggerMET")
#     return df_trig

def trigger_filter(df, isMC, year, DataMuon=None):
    hlt_muon_dict       = {
                            2022: "(HLT_IsoMu24 || HLT_Mu50 || HLT_CascadeMu100 || HLT_HighPtTkMu100)", # https://twiki.cern.ch/twiki/bin/viewauth/CMS/MuonHLT
                            2023: "(HLT_IsoMu24 || HLT_Mu50 || HLT_CascadeMu100 || HLT_HighPtTkMu100)",
                            2024: "(HLT_IsoMu24 || HLT_Mu50 || HLT_CascadeMu100 || HLT_HighPtTkMu100)"
                            }
    hlt_muon            = hlt_muon_dict[year]

    if isMC:
        hlt_string      = hlt_muon
    else:
        # Avoid double counting between DataMuon and DataJetMET datasets
        if DataMuon:
            hlt_string  = hlt_muon
        else:
            hlt_string  = "!"+hlt_muon
    print(f"Applying trigger selection: {hlt_string}")
    df_trig             = df.Filter(hlt_string, "trigger selection")
    return df_trig

############### top selection ########################
def select_top(df, isMC, year):
    # Top_Resolved_wp = { "10%": 0.1422998, "5%": 0.29475874, "1%": 0.59264845, "0.1%": 0.86580896}
    # # Top_Resolved_wp = { "10%": 0.1, "5%": 0.3, "1%": 0.59264845, "0.1%": 0.86580896}
    # Top_Mixed_wp    = { "10%": 0.7214655876159668, "5%": 0.8474694490432739, "1%" : 0.9436638951301575, "0.1%": 0.9789741635322571}
    # Top_Merged_wp   = { "10%": 0.8, "5%": 0.9, "1%": 1., "0.1%": 1.} #to double-check these wp values
    
    if year in [2022,2023]:
        df        = df.Define("TopMerged_TopScore_nominal", "FatJet_particleNetWithMass_TvsQCD")
    elif year in [2024]:
        df        = df.Define("TopMerged_TopScore_nominal", "FatJet_globalParT3_withMassTopvsQCD")

    # return indices of the FatJet with particleNet score over the thresholds 

    df_goodtopMer = df.Define("LooseTopMer_idx", f"select_TopMer(TopMerged_TopScore_nominal, GoodFatJet_idx, {Top_Merged_wp['10%']})")\
                      .Define("TightTopMer_idx", f"select_TopMer(TopMerged_TopScore_nominal, GoodFatJet_idx, {Top_Merged_wp['5%']})")\
                      .Define("LooseNOTTightTopMer_idx", f"SubtractIntVectors(LooseTopMer_idx, TightTopMer_idx)")
    # return indices of the TopMixed over the threshold with any object in common
    df_goodtopMix = df_goodtopMer.Define("LooseTopMix_idx", f"select_TopMix(TopMixed_TopScore_nominal, TopMixed_idxFatJet, TopMixed_idxJet0, TopMixed_idxJet1, TopMixed_idxJet2, GoodJet_idx, GoodFatJet_idx, {Top_Mixed_wp['10%']})")\
                            .Define("TightTopMix_idx", f"select_TopMix(TopMixed_TopScore_nominal, TopMixed_idxFatJet, TopMixed_idxJet0, TopMixed_idxJet1, TopMixed_idxJet2, GoodJet_idx, GoodFatJet_idx, {Top_Mixed_wp['5%']})")\
                            .Define("LooseNOTTightTopMix_idx", f"SubtractIntVectors(LooseTopMix_idx, TightTopMix_idx)")
    # return indices of the TopResolved over the threshold with any object in common
    df_goodtopRes = df_goodtopMix.Define("LooseTopRes_idx", f"select_TopRes(TopResolved_TopScore_nominal, TopResolved_idxJet0, TopResolved_idxJet1, TopResolved_idxJet2, GoodJet_idx, {Top_Resolved_wp['10%']})")\
                            .Define("TightTopRes_idx", f"select_TopRes(TopResolved_TopScore_nominal, TopResolved_idxJet0, TopResolved_idxJet1, TopResolved_idxJet2, GoodJet_idx, {Top_Resolved_wp['5%']})")\
                            .Define("LooseNOTTightTopRes_idx", f"SubtractIntVectors(LooseTopRes_idx, TightTopRes_idx)")

    # extra-tight (XT, 1% mistag) tops, "1%" WP of TopTagging_WorkingPoints.json
    df_goodtopXT = df_goodtopRes.Define("XTightTopMer_idx",     f"select_TopMer(TopMerged_TopScore_nominal, GoodFatJet_idx, {Top_Merged_wp['1%']})")\
                                .Define("XTightTopMix_idx",     f"select_TopMix(TopMixed_TopScore_nominal, TopMixed_idxFatJet, TopMixed_idxJet0, TopMixed_idxJet1, TopMixed_idxJet2, GoodJet_idx, GoodFatJet_idx, {Top_Mixed_wp['1%']})")\
                                .Define("XTightTopRes_idx",     f"select_TopRes(TopResolved_TopScore_nominal, TopResolved_idxJet0, TopResolved_idxJet1, TopResolved_idxJet2, GoodJet_idx, {Top_Resolved_wp['1%']})")
    df_goodtopXT = df_goodtopXT.Define("TightNOTXTightTopMer_idx",  "SubtractIntVectors(TightTopMer_idx, XTightTopMer_idx)")\
                               .Define("TightNOTXTightTopMix_idx",  "SubtractIntVectors(TightTopMix_idx, XTightTopMix_idx)")\
                               .Define("TightNOTXTightTopRes_idx",  "SubtractIntVectors(TightTopRes_idx, XTightTopRes_idx)")

    df_nTops = df_goodtopXT.Define("nLooseTopResolved", "nTop(LooseTopRes_idx)")\
                            .Define("nLooseTopMixed", "nTop(LooseTopMix_idx)")\
                            .Define("nLooseTopMerged", "nTop(LooseTopMer_idx)")\
                            .Define("nTightTopResolved", "nTop(TightTopRes_idx)")\
                            .Define("nTightTopMixed", "nTop(TightTopMix_idx)")\
                            .Define("nTightTopMerged", "nTop(TightTopMer_idx)")\
                            .Define("nXTightTopResolved", "nTop(XTightTopRes_idx)")\
                            .Define("nXTightTopMixed", "nTop(XTightTopMix_idx)")\
                            .Define("nXTightTopMerged", "nTop(XTightTopMer_idx)")

    # EventTopCategory (see select_TopCategory in postselection.h), same as the step 2:
    #   1-3 XT, 4-6 Tight-not-XT, 7-9 Loose-not-Tight (Resolved, Mixed, Merged), 10 else
    df_topcategory = df_nTops.Define("EventTopCategory", "select_TopCategory(XTightTopMer_idx, XTightTopMix_idx, XTightTopRes_idx, TightNOTXTightTopMer_idx, TightNOTXTightTopMix_idx, TightNOTXTightTopRes_idx, LooseNOTTightTopMer_idx, LooseNOTTightTopMix_idx, LooseNOTTightTopRes_idx)")

    df_topselected = df_topcategory.Define("Top_idx",
                                           "select_bestTopInCategory(EventTopCategory, XTightTopMer_idx, XTightTopMix_idx, XTightTopRes_idx, TightNOTXTightTopMer_idx, TightNOTXTightTopMix_idx, TightNOTXTightTopRes_idx, LooseNOTTightTopMer_idx, LooseNOTTightTopMix_idx, LooseNOTTightTopRes_idx, TopMerged_TopScore_nominal, TopMixed_TopScore_nominal, TopResolved_TopScore_nominal)")
    # return best top idx wrt category --> the idx is referred to the list of candidates fixed by the EventTopCategory
    df_topvariables = df_topselected.Define("Top_pt", "select_TopVar(EventTopCategory, Top_idx, FatJet_pt_nominal, TopMixed_pt_nominal, TopResolved_pt_nominal)")\
                        .Define("Top_eta", "select_TopVar(EventTopCategory, Top_idx, FatJet_eta, TopMixed_eta, TopResolved_eta)")\
                        .Define("Top_phi", "select_TopVar(EventTopCategory, Top_idx, FatJet_phi, TopMixed_phi, TopResolved_phi)")\
                        .Define("Top_mass", "select_TopVar(EventTopCategory, Top_idx, FatJet_mass_nominal, TopMixed_mass_nominal, TopResolved_mass_nominal)")\
                        .Define("Top_score", "select_TopVar(EventTopCategory, Top_idx, TopMerged_TopScore_nominal, TopMixed_TopScore_nominal, TopResolved_TopScore_nominal)")

    if isMC:
        df_topvariables = df_topvariables.Define("Top_truth", "select_TopVar(EventTopCategory, Top_idx, FatJet_matched, TopMixed_truth, TopResolved_truth)")
    # NB: TopTruth for Merged is replaced with FatJet_matched, the variable is between 0 and 3 
    # where 3 means true end less than 3 means false 

    # Mixed/Resolved probes: candidate with the highest score among the candidates made of GoodJet (and GoodFatJet), the same check as
    # the Mixed/Resolved tops of step 2 (select_TopMix/select_TopRes with wp=-1: no score cut, candidates sorted by decreasing score);
    # -1 if the event has no such candidate (the BestTop*_ variables are then -1, and semilepPreselMixed/Resolved require BestTop*_idx>=0).
    # Merged probe: FatJet with the highest score among the GoodFatJet (pt_nominal>200, |eta|<2.4, jetId==6), the same objects as the Merged tops of step 2;
    # -1 if the event has no GoodFatJet (the BestTopMerged_* variables are then -1, and semilepPreselMerged requires BestTopMerged_idx>=0).
    # Before, ArgMax over all the FatJet returned 0 also for events without FatJet, and FatJet_*[0] was read out of range.
    df_topselected = df_topvariables.Define("GoodTopRes_idx",                                                               "select_TopRes(TopResolved_TopScore_nominal, TopResolved_idxJet0, TopResolved_idxJet1, TopResolved_idxJet2, GoodJet_idx, -1.0)")\
                                    .Define("GoodTopMix_idx",                                                               "select_TopMix(TopMixed_TopScore_nominal, TopMixed_idxFatJet, TopMixed_idxJet0, TopMixed_idxJet1, TopMixed_idxJet2, GoodJet_idx, GoodFatJet_idx, -1.0)")\
                                    .Define("BestTopResolved_idx",                                                          "GoodTopRes_idx.size() > 0 ? GoodTopRes_idx[0] : -1")\
                                    .Define("BestTopMixed_idx",                                                             "GoodTopMix_idx.size() > 0 ? GoodTopMix_idx[0] : -1")\
                                    .Define("BestTopMerged_idx",                                                            "GoodFatJet_idx.size() > 0 ? (int)GoodFatJet_idx[ArgMax(Take(TopMerged_TopScore_nominal, GoodFatJet_idx))] : -1")\
                                    .Define("JetBTagMedium_NotInsideBestTopMixed_idx",                                      "JetBTag_NotInsideBestTopCand_idx(JetBTagMedium_idx, TopMixed_idxJet0, TopMixed_idxJet1, TopMixed_idxJet2, BestTopMixed_idx)")\
                                    .Define("JetBTagMedium_NotInsideBestTopMixed_NotInsideBestTopResolved_idx",             "JetBTag_NotInsideBestTopCand_idx(JetBTagMedium_NotInsideBestTopMixed_idx, TopResolved_idxJet0, TopResolved_idxJet1, TopResolved_idxJet2, BestTopResolved_idx)")\
                                    .Define("JetBTagTight_NotInsideBestTopMixed_idx",                                       "JetBTag_NotInsideBestTopCand_idx(JetBTagTight_idx, TopMixed_idxJet0, TopMixed_idxJet1, TopMixed_idxJet2, BestTopMixed_idx)")\
                                    .Define("JetBTagTight_NotInsideBestTopMixed_NotInsideBestTopResolved_idx",              "JetBTag_NotInsideBestTopCand_idx(JetBTagTight_NotInsideBestTopMixed_idx, TopResolved_idxJet0, TopResolved_idxJet1, TopResolved_idxJet2, BestTopResolved_idx)")\

    df_topvariables = df_topselected.Define("BestTopResolved_pt",       "BestTopResolved_idx >= 0 ? TopResolved_pt_nominal[BestTopResolved_idx]       : -1.f")\
                                    .Define("BestTopResolved_eta",      "BestTopResolved_idx >= 0 ? TopResolved_eta[BestTopResolved_idx]              : -1.f")\
                                    .Define("BestTopResolved_phi",      "BestTopResolved_idx >= 0 ? TopResolved_phi[BestTopResolved_idx]              : -1.f")\
                                    .Define("BestTopResolved_mass",     "BestTopResolved_idx >= 0 ? TopResolved_mass_nominal[BestTopResolved_idx]     : -1.f")\
                                    .Define("BestTopResolved_score",    "BestTopResolved_idx >= 0 ? TopResolved_TopScore_nominal[BestTopResolved_idx] : -1.f")\
                                    .Define("BestTopMixed_pt",          "BestTopMixed_idx >= 0 ? TopMixed_pt_nominal[BestTopMixed_idx]                : -1.f")\
                                    .Define("BestTopMixed_eta",         "BestTopMixed_idx >= 0 ? TopMixed_eta[BestTopMixed_idx]                       : -1.f")\
                                    .Define("BestTopMixed_phi",         "BestTopMixed_idx >= 0 ? TopMixed_phi[BestTopMixed_idx]                       : -1.f")\
                                    .Define("BestTopMixed_mass",        "BestTopMixed_idx >= 0 ? TopMixed_mass_nominal[BestTopMixed_idx]              : -1.f")\
                                    .Define("BestTopMixed_score",       "BestTopMixed_idx >= 0 ? TopMixed_TopScore_nominal[BestTopMixed_idx]          : -1.f")\
                                    .Define("BestTopMerged_pt",         "BestTopMerged_idx >= 0 ? FatJet_pt_nominal[BestTopMerged_idx]          : -1.f")\
                                    .Define("BestTopMerged_eta",        "BestTopMerged_idx >= 0 ? FatJet_eta[BestTopMerged_idx]                 : -1.f")\
                                    .Define("BestTopMerged_phi",        "BestTopMerged_idx >= 0 ? FatJet_phi[BestTopMerged_idx]                 : -1.f")\
                                    .Define("BestTopMerged_mass",       "BestTopMerged_idx >= 0 ? FatJet_mass_nominal[BestTopMerged_idx]        : -1.f")\
                                    .Define("BestTopMerged_score",      "BestTopMerged_idx >= 0 ? TopMerged_TopScore_nominal[BestTopMerged_idx] : -1.f")\
                                    .Define("BestTopResolved_passLoose",    f"BestTopResolved_score>={Top_Resolved_wp['10%']}")\
                                    .Define("BestTopResolved_passTight",    f"BestTopResolved_score>={Top_Resolved_wp['5%']}")\
                                    .Define("BestTopMixed_passLoose",       f"BestTopMixed_score>={Top_Mixed_wp['10%']}")\
                                    .Define("BestTopMixed_passTight",       f"BestTopMixed_score>={Top_Mixed_wp['5%']}")\
                                    .Define("BestTopMerged_passLoose",      f"BestTopMerged_score>={Top_Merged_wp['10%']}")\
                                    .Define("BestTopMerged_passTight",      f"BestTopMerged_score>={Top_Merged_wp['5%']}")
    # extra-tight (XT, 1%) probes
    df_topvariables = df_topvariables.Define("BestTopResolved_passXTight",   f"BestTopResolved_score>={Top_Resolved_wp['1%']}")\
                                     .Define("BestTopMixed_passXTight",      f"BestTopMixed_score>={Top_Mixed_wp['1%']}")\
                                     .Define("BestTopMerged_passXTight",     f"BestTopMerged_score>={Top_Merged_wp['1%']}")

    if isMC:
        df_topvariables = df_topvariables.Define("TopResolvedMatched_to_GenTop_dR0p2",  "TopMatched_to_GenTop_with_dR(TopGenTopPart_eta, TopGenTopPart_phi, BestTopResolved_eta, BestTopResolved_phi, 0.2)")\
                                         .Define("TopMixedMatched_to_GenTop_dR0p2",     "TopMatched_to_GenTop_with_dR(TopGenTopPart_eta, TopGenTopPart_phi, BestTopMixed_eta, BestTopMixed_phi, 0.2)")\
                                         .Define("TopMergedMatched_to_GenTop_dR0p2",    "TopMatched_to_GenTop_with_dR(TopGenTopPart_eta, TopGenTopPart_phi, BestTopMerged_eta, BestTopMerged_phi, 0.2)")
    else:
        df_topvariables = df_topvariables.Define("TopResolvedMatched_to_GenTop_dR0p2",  "1.")\
                                         .Define("TopMixedMatched_to_GenTop_dR0p2",     "1.")\
                                         .Define("TopMergedMatched_to_GenTop_dR0p2",    "1.")

    return df_topvariables

def tag_toplep(df):
    df_toplep   = df.Filter("nTightMuon==1 && nLooseMuon==1",                  "exactly 1 tight muon and no extra loose muon")\
                    .Filter("nVetoElectron==0",                                "no veto electron")\
                    .Filter("nJetBtagTight>0",                                 "at least 1 tight b-tagged jet")
                    # .Filter("nJetBtagMedium>0",                                "at least 1 medium b-tagged jet")

    df_toplep   = df_toplep.Define("dR_bJet_GoodMuon",                         "dR_bJets_to_GoodMuons_within_dRthr(TightMuon_idx, Muon_eta, Muon_phi, JetBTagTight_NotInsideBestTopMixed_NotInsideBestTopResolved_idx, Jet_eta, Jet_phi, 0.4, 2.0)")\
                           .Define("bidx_bJet_GoodMuon",                       "bidx_bJets_to_GoodMuons_within_dRthr(TightMuon_idx, Muon_eta, Muon_phi, JetBTagTight_NotInsideBestTopMixed_NotInsideBestTopResolved_idx, Jet_eta, Jet_phi, 0.4, 2.0)")\
                           .Define("midx_bJet_GoodMuon",                       "midx_bJets_to_GoodMuons_within_dRthr(TightMuon_idx, Muon_eta, Muon_phi, JetBTagTight_NotInsideBestTopMixed_NotInsideBestTopResolved_idx, Jet_eta, Jet_phi, 0.4, 2.0)")\
                           .Define("bJet_TopLep_idx",                          "dR_bJet_GoodMuon.size() > 0 ? bidx_bJet_GoodMuon[ArgMin(dR_bJet_GoodMuon)] : -1")\
                           .Define("mu_TopLep_idx",                            "dR_bJet_GoodMuon.size() > 0 ? midx_bJet_GoodMuon[ArgMin(dR_bJet_GoodMuon)] : -1")\
                           .Define("dR_muTopLep_bJetTopLep",                   "dR_bJet_GoodMuon.size() > 0 ? deltaR(Muon_eta[mu_TopLep_idx], Muon_phi[mu_TopLep_idx], Jet_eta[bJet_TopLep_idx], Jet_phi[bJet_TopLep_idx]) : -1")\
                           .Define("dPhi_muTopLep_MET",                        "dR_bJet_GoodMuon.size() > 0 ? deltaPhi(Muon_phi[mu_TopLep_idx], PuppiMET_T1_phi_nominal) : -1000")\
                           .Define("dPhi_bJetTopLep_MET",                      "dR_bJet_GoodMuon.size() > 0 ? deltaPhi(Jet_phi[bJet_TopLep_idx], PuppiMET_T1_phi_nominal) : -1000")\
                           .Define("dR_bJetTopLep_BestTopResolved",            "dR_bJet_GoodMuon.size() > 0 ? deltaR(Jet_eta[bJet_TopLep_idx], Jet_phi[bJet_TopLep_idx], BestTopResolved_eta, BestTopResolved_phi) : -1")\
                           .Define("dR_bJetTopLep_BestTopMixed",               "dR_bJet_GoodMuon.size() > 0 ? deltaR(Jet_eta[bJet_TopLep_idx], Jet_phi[bJet_TopLep_idx], BestTopMixed_eta, BestTopMixed_phi) : -1")\
                           .Define("dR_bJetTopLep_BestTopMerged",              "dR_bJet_GoodMuon.size() > 0 ? deltaR(Jet_eta[bJet_TopLep_idx], Jet_phi[bJet_TopLep_idx], BestTopMerged_eta, BestTopMerged_phi) : -1")\
                           .Define("dR_muTopLep_BestTopResolved",              "dR_bJet_GoodMuon.size() > 0 ? deltaR(Muon_eta[mu_TopLep_idx], Muon_phi[mu_TopLep_idx], BestTopResolved_eta, BestTopResolved_phi) : -1")\
                           .Define("dR_muTopLep_BestTopMixed",                 "dR_bJet_GoodMuon.size() > 0 ? deltaR(Muon_eta[mu_TopLep_idx], Muon_phi[mu_TopLep_idx], BestTopMixed_eta, BestTopMixed_phi) : -1")\
                           .Define("dR_muTopLep_BestTopMerged",                "dR_bJet_GoodMuon.size() > 0 ? deltaR(Muon_eta[mu_TopLep_idx], Muon_phi[mu_TopLep_idx], BestTopMerged_eta, BestTopMerged_phi) : -1")\
                           .Define("W_pt",                                     "dR_bJet_GoodMuon.size() > 0 ? WtoLNu_pt(Muon_pt[mu_TopLep_idx], Muon_eta[mu_TopLep_idx], Muon_phi[mu_TopLep_idx], Muon_mass[mu_TopLep_idx], PuppiMET_T1_pt_nominal, 0, PuppiMET_T1_phi_nominal, 0) : -1000")\
                           .Define("W_phi",                                    "dR_bJet_GoodMuon.size() > 0 ? WtoLNu_phi(Muon_pt[mu_TopLep_idx], Muon_eta[mu_TopLep_idx], Muon_phi[mu_TopLep_idx], Muon_mass[mu_TopLep_idx], PuppiMET_T1_pt_nominal, 0, PuppiMET_T1_phi_nominal, 0) : -1000")\
                           .Define("MT_W",                                     "dR_bJet_GoodMuon.size() > 0 ? TransverseMass_part1part2(Muon_pt[mu_TopLep_idx], Muon_phi[mu_TopLep_idx], PuppiMET_T1_pt_nominal, PuppiMET_T1_phi_nominal) : -1000")\
                           .Define("MT_lb",                                    "dR_bJet_GoodMuon.size() > 0 ? TransverseMass_part1part2(Muon_pt[mu_TopLep_idx], Muon_phi[mu_TopLep_idx], Jet_pt_nominal[bJet_TopLep_idx], Jet_phi[bJet_TopLep_idx]) : -1000")\
                           .Define("MT_toplep",                                "dR_bJet_GoodMuon.size() > 0 ? TransverseMass_part1part2(W_pt, W_phi, Jet_pt_nominal[bJet_TopLep_idx], Jet_phi[bJet_TopLep_idx]) : -1000")\
                           .Define("TopLep_mass",                              "dR_bJet_GoodMuon.size() > 0 ? TopReco::TopMassFromPtEtaPhiM("
                                                                                                              "Muon_pt[mu_TopLep_idx], Muon_eta[mu_TopLep_idx], Muon_phi[mu_TopLep_idx], Muon_mass[mu_TopLep_idx], "
                                                                                                              "Jet_pt_nominal[bJet_TopLep_idx], Jet_eta[bJet_TopLep_idx], Jet_phi[bJet_TopLep_idx], Jet_mass_nominal[bJet_TopLep_idx], "
                                                                                                              "PuppiMET_T1_pt_nominal, PuppiMET_T1_phi_nominal) : -1000")\
                           .Define("TopLep_pt",                                "dR_bJet_GoodMuon.size() > 0 ? TopReco::TopPtFromPtEtaPhiM("                                                                                   
                                                                                                              "Muon_pt[mu_TopLep_idx], Muon_eta[mu_TopLep_idx], Muon_phi[mu_TopLep_idx], Muon_mass[mu_TopLep_idx], "
                                                                                                              "Jet_pt_nominal[bJet_TopLep_idx], Jet_eta[bJet_TopLep_idx], Jet_phi[bJet_TopLep_idx], Jet_mass_nominal[bJet_TopLep_idx], "
                                                                                                              "PuppiMET_T1_pt_nominal, PuppiMET_T1_phi_nominal) : -1000")\
                           .Define("TopLep_mtw",                               "dR_bJet_GoodMuon.size() > 0 ? TopReco::TopMtwFromPtEtaPhiM("                                                                                   
                                                                                                              "Muon_pt[mu_TopLep_idx], Muon_eta[mu_TopLep_idx], Muon_phi[mu_TopLep_idx], Muon_mass[mu_TopLep_idx], "
                                                                                                              "Jet_pt_nominal[bJet_TopLep_idx], Jet_eta[bJet_TopLep_idx], Jet_phi[bJet_TopLep_idx], Jet_mass_nominal[bJet_TopLep_idx], "
                                                                                                              "PuppiMET_T1_pt_nominal, PuppiMET_T1_phi_nominal) : -1000")\
                           .Define("TopLep_eta",                               "dR_bJet_GoodMuon.size() > 0 ? TopReco::TopEtaFromPtEtaPhiM("                                                                                   
                                                                                                              "Muon_pt[mu_TopLep_idx], Muon_eta[mu_TopLep_idx], Muon_phi[mu_TopLep_idx], Muon_mass[mu_TopLep_idx], "
                                                                                                              "Jet_pt_nominal[bJet_TopLep_idx], Jet_eta[bJet_TopLep_idx], Jet_phi[bJet_TopLep_idx], Jet_mass_nominal[bJet_TopLep_idx], "
                                                                                                              "PuppiMET_T1_pt_nominal, PuppiMET_T1_phi_nominal) : -1000")\
                           .Define("TopLep_phi",                               "dR_bJet_GoodMuon.size() > 0 ? TopReco::TopPhiFromPtEtaPhiM("                                                                                   
                                                                                                              "Muon_pt[mu_TopLep_idx], Muon_eta[mu_TopLep_idx], Muon_phi[mu_TopLep_idx], Muon_mass[mu_TopLep_idx], "
                                                                                                              "Jet_pt_nominal[bJet_TopLep_idx], Jet_eta[bJet_TopLep_idx], Jet_phi[bJet_TopLep_idx], Jet_mass_nominal[bJet_TopLep_idx], "
                                                                                                              "PuppiMET_T1_pt_nominal, PuppiMET_T1_phi_nominal) : -1000")
    return df_toplep


def defineWeights(df, sampleflag, sample_process):
    if sampleflag:
        df = df.Define("pdf_total_weights", "PdfWeight_variations(LHEPdfWeight, "+ str(ntot_events[d.label][s.label]) +")")\
                .Define("pdf_totalSF", "pdf_total_weights[0]")\
                .Define("pdf_totalUp", "pdf_total_weights[1]")\
                .Define("pdf_totalDown", "pdf_total_weights[2]")\
                .Define("QCDScaleSF", "LHEScaleWeight[4]")\
                .Define("ISRSF", "1.f")\
                .Define("FSRSF", "1.f")\
                .Define("ISRUp", "PSWeight.size() == 4 ? PSWeight[2] : 1.f")\
                .Define("ISRDown", "PSWeight.size() == 4 ? PSWeight[0] : 1.f")\
                .Define("FSRUp", "PSWeight.size() == 4 ? PSWeight[3] : 1.f")\
                .Define("FSRDown", "PSWeight.size() == 4 ? PSWeight[1] : 1.f")
        # as in step 2: PSWeight (w_var / w_nominal): [0] isr murfac=2.0, [1] fsr murfac=2.0, [2] isr murfac=0.5, [3] fsr murfac=0.5.
        # Up = murfac 0.5 (larger alpha_s, more radiation), Down = murfac 2.0, the same weight for every event (coherent
        # variation). The old PSWeight_variations took the per-event max/min of the two weights, which inflates the
        # variations (FSR on TT: +-41% instead of +2/-4%).

        if "ZJets" in sample_process:
            df = df.Define("NLOEW", "nloewcorrectionZ(1., GenPart_pdgId, GenPart_pt, GenPart_statusFlags)")
        elif "WJets" in sample_process:
            df = df.Define("NLOEW", "nloewcorrectionW(1., GenPart_pdgId, GenPart_pt, GenPart_statusFlags)")
        else:
            df = df.Define("NLOEW", "1.0f")

    else:
        df = df
    return df

def add_BTagFixedWPScaleFactor(df, era, sample_process):
    # as in step 2: b-tag event weight with fixed WPs L/M/T (BTV multi-WP method), MC efficiency maps from BTagEfficiency/
    # only b jets are reweighted (c and light jets keep factor 1, see GetBTagEventWeight_FixedWP)
    # TT, TW and ZJetsToNuNu use their own map; QCD and WJets use the TT+TW+ZJetsToNuNu map
    eff_names           = [c["name"] for c in json.load(open(BTagEff_CorrLibFilePath_dict[era]))["corrections"]]
    if sample_process in ["QCD", "WJets"]:
        eff_name        = "UParTAK4_efficiency_TT_TW_ZJetsToNuNu"
    elif f"UParTAK4_efficiency_{sample_process}" in eff_names:
        eff_name        = f"UParTAK4_efficiency_{sample_process}"
    else:
        eff_name        = "UParTAK4_efficiency_TT"                          # no map for this process: closest topology, top + real b jets
    print("b-tag efficiency map: ", eff_name)
    return df.Define("SFbtag_nominal", f'GetBTagEventWeight_FixedWP("{BTV_CorrLibFilePath_dict[era]}", "{BTagEff_CorrLibFilePath_dict[era]}", "{eff_name}", GoodJet_idx, Jet_pt_nominal, Jet_eta, RVec<int>(Jet_hadronFlavour), Jet_btagUParTAK4B, btagUParTAK4B_looseWP_2024, btagUParTAK4B_mediumWP_2024, btagUParTAK4B_tightWP_2024)')

def energetic_variations(df):
    #  Da aggiungere variazione dei fatjet
    df_sys = df.Vary(["Jet_pt_nominal", "Jet_mass_nominal", "FatJet_pt_nominal", "FatJet_mass_nominal", "PuppiMET_T1_pt_nominal_vec", "PuppiMET_T1_phi_nominal_vec", "TopMixed_pt_nominal", "TopResolved_pt_nominal", "TopMixed_mass_nominal", "TopResolved_mass_nominal",  "TopMixed_TopScore_nominal", "TopResolved_TopScore_nominal"], "RVec<RVec<RVec<float>>>{{Jet_pt_jerdown, Jet_pt_jerup}, {Jet_mass_jerdown, Jet_mass_jerup}, {FatJet_pt_jerdown, FatJet_pt_jerup}, {FatJet_mass_jerdown, FatJet_mass_jerup}, {PuppiMET_T1_pt_jerdown_vec, PuppiMET_T1_pt_jerup_vec}, {PuppiMET_T1_phi_jerdown_vec, PuppiMET_T1_phi_jerup_vec}, {TopMixed_pt_jerdown, TopMixed_pt_jerup}, {TopResolved_pt_jerdown, TopResolved_pt_jerup}, {TopMixed_mass_jerdown, TopMixed_mass_jerup}, {TopResolved_mass_jerdown, TopResolved_mass_jerup}, {TopMixed_TopScore_jerdown, TopMixed_TopScore_jerup}, {TopResolved_TopScore_jerdown, TopResolved_TopScore_jerup}}", variationTags=["down", "up"], variationName="jer")\
               .Vary(["Jet_pt_nominal", "Jet_mass_nominal", "FatJet_pt_nominal", "FatJet_mass_nominal", "PuppiMET_T1_pt_nominal_vec", "PuppiMET_T1_phi_nominal_vec", "TopMixed_pt_nominal", "TopResolved_pt_nominal", "TopMixed_mass_nominal", "TopResolved_mass_nominal",  "TopMixed_TopScore_nominal", "TopResolved_TopScore_nominal"], "RVec<RVec<RVec<float>>>{{Jet_pt_jesTotaldown, Jet_pt_jesTotalup}, {Jet_mass_jesTotaldown, Jet_mass_jesTotalup}, {FatJet_pt_jesTotaldown, FatJet_pt_jesTotalup}, {FatJet_mass_jesTotaldown, FatJet_mass_jesTotalup}, {PuppiMET_T1_pt_jesTotaldown_vec, PuppiMET_T1_pt_jesTotalup_vec}, {PuppiMET_T1_phi_jesTotaldown_vec, PuppiMET_T1_phi_jesTotalup_vec}, {TopMixed_pt_jesTotaldown, TopMixed_pt_jesTotalup}, {TopResolved_pt_jesTotaldown, TopResolved_pt_jesTotalup}, {TopMixed_mass_jesTotaldown, TopMixed_mass_jesTotalup}, {TopResolved_mass_jesTotaldown, TopResolved_mass_jesTotalup}, {TopMixed_TopScore_jesTotaldown, TopMixed_TopScore_jesTotalup}, {TopResolved_TopScore_jesTotaldown, TopResolved_TopScore_jesTotalup}}", variationTags=["down", "up"], variationName="jesTotal")
    return df_sys
def SF_variations(df):
    # as in step 2. QCDScale: the 6 coherent (muR, muF) variations of LHEScaleWeight (NanoAOD order [i] = (muR, muF): [0] (0.5,0.5),
    # [1] (0.5,1), [2] (0.5,2), [3] (1,0.5), [4] (1,1) nominal, [5] (1,2), [6] (2,0.5), [7] (2,1), [8] (2,2)), without the
    # anti-correlated [2] and [6] (7-point envelope); savehisto writes QCDScale_up/down as their bin-by-bin envelope.
    df_sys = df.Vary("puWeight", "RVec<float>{puWeightDown, puWeightUp}", variationTags=["down", "up"], variationName="pu")\
               .Vary("pdf_totalSF", "RVec<float>{pdf_totalDown, pdf_totalUp}", variationTags=["down", "up"], variationName="pdf_total")\
               .Vary("QCDScaleSF", "RVec<float>{LHEScaleWeight[0], LHEScaleWeight[1], LHEScaleWeight[3], LHEScaleWeight[5], LHEScaleWeight[7], LHEScaleWeight[8]}",
                     variationTags=["muR0p5muF0p5", "muR0p5muF1", "muR1muF0p5", "muR1muF2", "muR2muF1", "muR2muF2"], variationName="QCDScale")\
               .Vary("ISRSF", "RVec<float>{ISRDown, ISRUp}", variationTags=["down", "up"], variationName="ISR")\
               .Vary("FSRSF", "RVec<float>{FSRDown, FSRUp}", variationTags=["down", "up"], variationName="FSR")
    return df_sys


t0 = datetime.now()
print("starting loop on datasets: ", [d.label for d in datasets])
print("Local time :", t0)
# print("requirements: "+cut)

outfile_dict            = {}
h                           = {}
h_2D                        = {}
if do_variations:
    h_varied                = {}

for d in datasets:

    s_list                  = []
    if hasattr(d, "components"):
        s_list              = d.components
    else:
        s_list              = [d]
    if 'Data' in d.label:
        isMC                = False
        sampleflag          = 0
    else:
        isMC                = True
        sampleflag          = 1

    c_                      = cut
    h[d.label]              = {}
    h_2D[d.label]           = {}
    if do_variations:
        h_varied[d.label]   = {}
    for s in s_list:
        # Data: muon trigger for the Muon datasets, vetoed for the JetMET ones (no double counting); set per component
        if isMC:
            DataMuon        = None
        elif "Muon" in s.label:
            DataMuon        = True
        elif "JetMET" in s.label:
            DataMuon        = False
        else:
            print(f"ERROR: Data component {s.label} is neither a Muon nor a JetMET dataset: trigger selection not defined")
            sys.exit(1)

        if tmpfold:
            repohisto_tmp = "/tmp/"+username+"/"
            if not os.path.exists(repohisto_tmp):
                os.makedirs(repohisto_tmp)
            repohisto_tmp = "/tmp/"+username+"/"+os.path.basename(os.path.normpath(hist_folder))+"_TrotaSF/"
            if not os.path.exists(repohisto_tmp):
                os.makedirs(repohisto_tmp)
            repohisto_tmp = "/tmp/"+username+"/"+os.path.basename(os.path.normpath(hist_folder))+"_TrotaSF/"+s.label+"/"
            if not os.path.exists(repohisto_tmp):
                os.makedirs(repohisto_tmp)
            outfile_path = repohisto_tmp+s.label+partname+'.root'
            print("outfile path is: ",outfile_path)
        else:
            outfile_path = repohisto+s.label+partname+'.root'
            
        outfile_dict[s.label] = outfile_path

        #repohisto_tmp   = "/tmp/"+username+"/"
        #   if not os.path.exists(repohisto_tmp):
        #        os.makedirs(repohisto_tmp)
        #    repohisto_tmp   = "/tmp/"+username+"/"+s.label+"_TrotaSF/"
        #    if not os.path.exists(repohisto_tmp):
        #        os.makedirs(repohisto_tmp)
        #    outfile_path = repohisto_tmp+s.label+partname+'.root'
        #    print("outfile path is: ",outfile_path)

        
        print("Processing dataset: ", s.label)
        sample_process      = s.process.split("_")[0] if hasattr(s, "process") else s.label.split("_")[0]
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
        era = ""
        if s.year == 2018:
            era = "2018"
        elif s.year == 2022:
            era = "2022"
            if s.EE==1:
                era = "2022EE"
        elif s.year == 2023:
            era = "2023"
            if s.EE==1:
                era = "2023postBPix"
        elif s.year == 2024:
            era = "2024"

        Top_Resolved_wp = TopTagging_WorkingPoints[era]["Resolved"]
        Top_Mixed_wp    = TopTagging_WorkingPoints[era]["Mixed"]
        Top_Merged_wp   = TopTagging_WorkingPoints[era]["Merged"]
        #-------------------------------------------------------------------------
        #########################  DF initialization #############################
        #-------------------------------------------------------------------------
        
        print("Initializing DataFrame for "+ s.label +" chain len = ", len(chain[d.label][s.label]))
        if len(chain[d.label][s.label])==1:
            print(chain[d.label][s.label])
        # df                  = ROOT.RDataFrame("Events", chain[d.label][s.label])
        df                  = ROOT.RDataFrame(tchains[d.label][s.label])
        # Step-1 top candidates store POSITIONS in the step-1 good jet/fatjet lists (tools.get_jet/get_fatjet): converted to Jet/FatJet indices
        # (before the Redefine of Jet_jetId for 2022/2023: the step-1 lists use the NanoAOD jetId)
        df                  = df.Define("StepOneGoodJet_idx",        "StepOne_GoodJet_idx(Jet_pt, Jet_eta, RVec<int>(Jet_jetId))")\
                                .Define("StepOneGoodFatJet_idx",     "StepOne_GoodFatJet_idx(FatJet_pt, FatJet_eta, RVec<int>(FatJet_jetId))")\
                                .Redefine("TopResolved_idxJet0",     "StepOneIdx_to_CollectionIdx(TopResolved_idxJet0, StepOneGoodJet_idx)")\
                                .Redefine("TopResolved_idxJet1",     "StepOneIdx_to_CollectionIdx(TopResolved_idxJet1, StepOneGoodJet_idx)")\
                                .Redefine("TopResolved_idxJet2",     "StepOneIdx_to_CollectionIdx(TopResolved_idxJet2, StepOneGoodJet_idx)")\
                                .Redefine("TopMixed_idxJet0",        "StepOneIdx_to_CollectionIdx(TopMixed_idxJet0, StepOneGoodJet_idx)")\
                                .Redefine("TopMixed_idxJet1",        "StepOneIdx_to_CollectionIdx(TopMixed_idxJet1, StepOneGoodJet_idx)")\
                                .Redefine("TopMixed_idxJet2",        "StepOneIdx_to_CollectionIdx(TopMixed_idxJet2, StepOneGoodJet_idx)")\
                                .Redefine("TopMixed_idxFatJet",      "StepOneIdx_to_CollectionIdx(TopMixed_idxFatJet, StepOneGoodFatJet_idx)")
        df                  = df.Define("PuppiMET_T1_pt_nominal_vec", "RVec<float>{ (float) PuppiMET_T1_pt_nominal}").Define("PuppiMET_T1_phi_nominal_vec", "RVec<float>{ (float) PuppiMET_T1_phi_nominal}")
        df                  = defineWeights(df, sampleflag, sample_process)

        if do_variations:
            df              = df.Define("PuppiMET_T1_pt_jerdown_vec", "RVec<float>{ (float) PuppiMET_T1_pt_jerdown}").Define("PuppiMET_T1_phi_jerdown_vec", "RVec<float>{ (float) PuppiMET_T1_phi_jerdown}")\
                                .Define("PuppiMET_T1_pt_jerup_vec", "RVec<float>{ (float) PuppiMET_T1_pt_jerup}").Define("PuppiMET_T1_phi_jerup_vec", "RVec<float>{ (float) PuppiMET_T1_phi_jerup}")\
                                .Define("PuppiMET_T1_pt_jesTotaldown_vec", "RVec<float>{ (float) PuppiMET_T1_pt_jesTotaldown}").Define("PuppiMET_T1_phi_jesTotaldown_vec", "RVec<float>{ (float) PuppiMET_T1_phi_jesTotaldown}")\
                                .Define("PuppiMET_T1_pt_jesTotalup_vec", "RVec<float>{ (float) PuppiMET_T1_pt_jesTotalup}").Define("PuppiMET_T1_phi_jesTotalup_vec", "RVec<float>{ (float) PuppiMET_T1_phi_jesTotalup}")
            df              = SF_variations(df)
            df              = energetic_variations(df)
        else:
            df              = df

        
        df_ismc             = df.Define("isMC", "isMC("+str(sampleflag)+")")
        df_year             = df_ismc.Define("year", str(s.year))
        df_hemveto          = df_year.Define("HEMVeto", "hemveto(Jet_eta, Jet_phi, Electron_eta, Electron_phi)")
        df_hemveto          = df_hemveto.Filter("(isMC || (year != 2018) || (HEMVeto || run<319077.))")
        # df_hlt              = trigger_filter(df_hemveto, s.label, sampleflag)
        df_hlt              = trigger_filter(df_hemveto, isMC, s.year, DataMuon)
        
        if isMC:
            df_hlt          = GenTopLep(df_hlt)
        else:
            df_hlt          = df_hlt

        if sampleflag:
            if "TT" in s.label:                                                                                                                     # topPt reweighting for TT only, for the other samples w_topPt is defined as 1
                if "hadr" in s.label:
                    df_hlt = df_hlt.Define("w_topPt", "topPtReweighting(TopGenTopPart_pt[0], TopGenTopPart_pt[1])")
                elif "semilep" in s.label:
                    df_hlt = df_hlt.Define("w_topPt", "topPtReweighting(TopGenTopPart_pt[0], TopGenLep_pt[0])")
                elif "dilep" in s.label:
                    df_hlt = df_hlt.Define("w_topPt", "topPtReweighting(TopGenLep_pt[0], TopGenLep_pt[1])")
            else:
                df_hlt = df_hlt.Define("w_topPt", "1.0")

        df_presel           = preselection(df_hlt, bTagAlg, s.year, EE)
        if sampleflag and s.year in [2024]:
            df_presel       = add_BTagFixedWPScaleFactor(df_presel, era, sample_process)       # 2022/2023: shape SF SFbtag_nominal of the step-1 files
        if sampleflag and not noRBTag:
            # normalization r of the shape b-tag SF (2022/2023), per process and nGoodJet, as in step 2; the fixed-WP SF of 2024 needs none
            if s.year in [2022, 2023]:
                if era not in rBTag_eras:
                    print(f"ERROR: no b-tag SF normalization r for {era} in {rBTag_CorrLibFilePath}")
                    sys.exit(1)
                print(f"b-tag SF normalization: rBTag({era}, {sample_process}, nGoodJet)")
                df_presel   = df_presel.Define("rBTag",     f'GetRBTag("{rBTag_CorrLibFilePath}", "{era}", "{sample_process}", nGoodJet, "nominal")')
            else:
                df_presel   = df_presel.Define("rBTag",     "1.0f")
        df_topsel           = select_top(df_presel, sampleflag, s.year)
        df_topsel           = df_topsel.Define("MT_T", "TransverseMass_part1part2(Top_pt, Top_phi, PuppiMET_T1_pt_nominal, PuppiMET_T1_phi_nominal)")
        df_topsel           = tag_toplep(df_topsel)

        ########################## Weights application ##########################
        if sampleflag:
            df_topsel       = df_topsel.Define("muonSF", f'GetMuonSF("{muonSF_dict[era]}", Muon_pt, Muon_eta, Muon_tightId, Muon_pfIsoId, "nominal")') # we only select events with only 1 TightMuon
            weights_list    = ["NLOEW", "muonSF", "(LHEWeight_originalXWGTUP/abs(LHEWeight_originalXWGTUP))", "pdf_totalSF", "QCDScaleSF", "ISRSF", "FSRSF"]
            if not noSFbtag:
                weights_list.append("SFbtag_nominal")
            if not noRBTag:
                weights_list.append("rBTag")
            if not noPuWeight:
                weights_list.append("puWeight")
            if not noTopPtWeight:
                weights_list.append("w_topPt")

            weights_expr    = "*".join(weights_list)
            print("weights expression:                  ", weights_expr)
            df_wnom         = df_topsel.Define("w_nominal",            f"{weights_expr}")
        else:
            df_wnom         = df_topsel.Define("w_nominal",            "1.0f")

        # command for printing the cutflow, add it in the SRs for all the bkgs
        # df_wnom.Report().Print()

        if do_snapshot:
            opts        = ROOT.RDF.RSnapshotOptions()
            opts.fLazy  = True
            fold        = folder
            snapshot_df = df_wnom.Snapshot("events_nominal", fold+"snap_"+s.label+".root", branches, opts)
            # print("./"+s.label+".root")
        if do_histos:
            s_cut = cut_string(cut)
            if len(var) != 0 :
                h[d.label][s.label] = bookhisto(df_wnom, regions_def, var, s_cut, "w_nominal", sampleflag, False)     # no cutflow print
            if len(var2d) != 0:
                h_2D[d.label][s.label] = bookhisto2D(df_wnom, regions_def, var2d, "w_nominal")

        
        if do_variations:
            # h [dataset][label][region][variable]
            print("applying vary")
            h_varied[d.label][s.label]={}
            for reg in regions_def.keys():
                h_varied[d.label][s.label][reg] = {}
                for v in var:
                    if "SFbtag" in v._name:
                        continue
                    h_varied[d.label][s.label][reg][v._name] = ROOT.RDF.Experimental.VariationsFor(h[d.label][s.label][reg][v._name])

if do_histos:
    print("All histos booked!")
    for d in datasets:
        if len(var):
            if do_variations:
                savehisto(d, h_varied, regions_def, var, s_cut, outfile_dict, variations, do_variations, ntot_events)
            else:
                savehisto(d, h, regions_def, var, s_cut, outfile_dict, variations, do_variations, ntot_events)
        if len(var2d) != 0:
            savehisto2d(d, h_2D, regions_def, var2d, repohisto, ntot_events)
        print(d.label + " histos saved")
if do_snapshot:
    snapshot_df.GetValue()
    print("Snapshot done!")
t1 = datetime.now()
print("Job finished in: ", t1-t0)
