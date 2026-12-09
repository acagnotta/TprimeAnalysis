import math
import numpy as np
from PhysicsTools.NanoAODTools.postprocessing.postselection.utils.variable import variable, variable2D    # classes in postselection/utils/variable.py


### Definition of requeriments for plots (cut), variables and regions

requirements = ""#"leptonveto" #"leptonveto && MET_pt>150 && MinDelta_phi>0.6"

######## 1D variables for histos

vars = []

# vars.append(variable(name = "SFbtag_nominal", title= "#omega_{b-tag SF}", nbins = 100, xmin = 0, xmax=2, MConly = True))

# vars.append(variable(name = "MET_pt", title= "p_{T}^{miss} [GeV]", nbins = 6, xmin = 200, xmax=800))
# vars.append(variable(name = "MET_phi", title= "MET #phi", nbins = 6, xmin = -math.pi, xmax=math.pi))
# vars.append(variable(name = "PuppiMET_pt", title= "p_{T}^{miss}(Puppi) [GeV]", nbins = 12, xmin = 200, xmax=800))
# vars.append(variable(name = "PuppiMET_phi", title= "MET #phi (Puppi) [GeV]", nbins = 6, xmin = -math.pi, xmax=math.pi))
vars.append(variable(name = "PuppiMET_T1_pt_nominal", title= "p_{T}^{miss}(Puppi) nominal [GeV]", nbins = 13, xmin = 200, xmax=850))
vars.append(variable(name = "PuppiMET_T1_phi_nominal", title= "Puppi MET #phi nominal", nbins = 6, xmin = -math.pi, xmax=math.pi))

vars.append(variable(name = "LeadingJetPt_pt", title= "Leading Jet p_{T} [GeV]", nbins = 8, xmin = 50, xmax=850))
# vars.append(variable(name = "LeadingJetPt_eta", title= "Leading Jet #eta", nbins = 8, xmin = -4, xmax=4))
# vars.append(variable(name = "LeadingJetPt_phi", title= "Leading Jet #phi", nbins = 6, xmin = -math.pi, xmax=math.pi))
# vars.append(variable(name = "LeadingJetPt_mass", title= "Leading Jet mass [GeV]", nbins = 10, xmin = 50, xmax=550))

vars.append(variable(name = "LeadingFatJetPt_pt", title= "Leading FatJet p_{T} [GeV]", nbins = 8, xmin = 50, xmax=850))
# vars.append(variable(name = "LeadingFatJetPt_eta", title= "Leading FatJet #eta", nbins = 8, xmin = -4, xmax=4))
# vars.append(variable(name = "LeadingFatJetPt_phi", title= "Leading FatJet #phi", nbins = 6, xmin = -math.pi, xmax=math.pi))
# vars.append(variable(name = "LeadingFatJetPt_mass", title= "Leading FatJet mass [GeV]", nbins = 10, xmin = 50, xmax=550))
# vars.append(variable(name = "LeadingFatJetPt_msoftdrop", title= "Leading FatJet m_{SD} [GeV]", nbins = 20, xmin = 70, xmax=110))
# vars.append(variable(name = "LeadingMuonPt_pt", title= "Leading Muon p_{T} [GeV]", nbins = 30, xmin = 0, xmax=300))
# vars.append(variable(name = "LeadingMuonPt_eta", title= "Leading Muon #eta", nbins = 8, xmin = -4, xmax=4))
# vars.append(variable(name = "LeadingMuonPt_phi", title= "Leading Muon #phi", nbins = 6, xmin = -math.pi, xmax=math.pi))
# vars.append(variable(name = "LeadingElectronPt_pt", title= "Leading Electron p_{T} [GeV]", nbins = 30, xmin = 0, xmax=300))
# vars.append(variable(name = "LeadingElectronPt_eta", title= "Leading Electron #eta", nbins = 8, xmin = -4, xmax=4))
# vars.append(variable(name = "LeadingElectronPt_phi", title= "Leading Electron #phi", nbins = 6, xmin = -math.pi, xmax=math.pi))

# vars.append(variable(name = "nTightTopMerged",      title= "# Top Candidate Merged",    nbins = 40, xmin = -0.5, xmax=80.5))
# vars.append(variable(name = "nTightTopMixed",       title= "# Top Candidate Mixed",     nbins = 40, xmin = -0.5, xmax=80.5))
# vars.append(variable(name = "nTightTopResolved",    title= "# Top Candidate Resolved",  nbins = 25, xmin = -0.5, xmax=49.5))
vars.append(variable(name = "nJet",                 title = "# Jet",                    nbins = 10, xmin = -0.5, xmax=9.5))
vars.append(variable(name = "nFatJet",              title = "# FatJet",                 nbins = 5,  xmin = -0.5, xmax=4.5))
vars.append(variable(name = "nGoodJet",             title = "# Good Jet",               nbins = 10, xmin = -0.5, xmax=9.5))
vars.append(variable(name = "nGoodFatJet",          title = "# Good FatJet",            nbins = 5,  xmin = -0.5, xmax=4.5))
vars.append(variable(name = "JetBTagScore",         title = "b-Jet Score",              nbins = 40, xmin = 0,    xmax=1, noUnOvFlowbin = True))
vars.append(variable(name = "nJetBtagLoose",        title = "# b-Jet (L) ",             nbins = 5,  xmin = -0.5, xmax = 4.5))
vars.append(variable(name = "nJetBtagMedium",       title = "# b-Jet (M)",              nbins = 5,  xmin = -0.5, xmax = 4.5))
vars.append(variable(name = "nJetBtagTight",        title = "# b-Jet (T)",              nbins = 5,  xmin = -0.5, xmax = 4.5))
vars.append(variable(name = "MinDelta_phi", title= "min #Delta #phi", nbins = 18, xmin = 0, xmax = math.pi))
# vars.append(variable(name = "MaxEta_jet", title= "max #eta jet", nbins = 5, xmin = 0, xmax = 5, noUnOvFlowbin=True))
vars.append(variable(name = "HT_eventHT", title= "event HT", nbins = 20, xmin = 0, xmax = 2000))
# vars.append(variable(name = "run", title= "Run Number", nbins = 5142, xmin = 315251.5, xmax = 320393.5))

vars.append(variable(name = "MHT", title= "event HT", nbins = 20, xmin = 0, xmax = 2000))
vars.append(variable(name = "PV_npvsGood", title= "Number of PV", nbins = 25, xmin = -0.5, xmax = 49.5))

vars.append(variable(name = "TopResolved_TopScore_nominal",     title= "Top Resolved Score",    nbins = 40, xmin = 0, xmax=1, noUnOvFlowbin = True))
vars.append(variable(name = "TopMixed_TopScore_nominal",        title= "Top Mixed Score",       nbins = 40, xmin = 0, xmax=1, noUnOvFlowbin = True))
vars.append(variable(name = "TopMerged_TopScore_nominal",       title= "Top Merged Score",      nbins = 40, xmin = 0, xmax=1, noUnOvFlowbin = True))


vars.append(variable(name = "EventTopCategory", title= "Top Category", nbins = 10, xmin = 0.5, xmax = 10.5))     # 1-3 XT, 4-6 Tight-not-XT, 7-9 Loose-not-Tight, 10 else
# vars.append(variable(name = "Top_truth", title= "Top Truth", nbins = 4, xmin = -0.5, xmax = 3.5, MConly = True))
# vars.append(variable(name = "EventTopCategoryWithTruth", title= "Top Category (only true)", nbins = 4, xmin = 0.5, xmax = 4.5, MConly = True))
vars.append(variable(name = "Top_mass",         title= "Top mass [GeV]", nbins = 30, xmin = 100, xmax=250, noUnOvFlowbin = True))
vars.append(variable(name = "Top_pt",           title= "Top p_{T} [GeV]", nbins = 30, xmin = 100, xmax=1000, noUnOvFlowbin = True))
vars.append(variable(name = "Top_score",        title= "Top Score", nbins = 40, xmin = 0, xmax=1, noUnOvFlowbin = True))
vars.append(variable(name = "MT_T",             title= "M_{T} [GeV]", nbins = 30, xmin = 500, xmax=2000, noUnOvFlowbin = True))
# vars.append(variable(name = "FatJet_msoftdrop_nominal", title= "FatJet m_{SD} [GeV]", nbins = 20, xmin = 70, xmax=110))


# vars.append(variable(name = "Top_isolationPtJetsdR04", title= "Top Iso p_{T} (#Delta R=0.4)", nbins = 20, xmin = 0, xmax=2, noUnOvFlowbin = True))
# vars.append(variable(name = "Top_isolationPtJetsdR06", title= "Top Iso p_{T} (#Delta R=0.6)", nbins = 20, xmin = 0, xmax=2, noUnOvFlowbin = True))
# vars.append(variable(name = "Top_isolationPtJetsdR08", title= "Top Iso p_{T} (#Delta R=0.8)", nbins = 20, xmin = 0, xmax=2, noUnOvFlowbin = True))
# vars.append(variable(name = "Top_isolationPtJetsdR12", title= "Top Iso p_{T} (#Delta R=1.2)", nbins = 20, xmin = 0, xmax=2, noUnOvFlowbin = True))
# vars.append(variable(name = "Top_isolationNJetsdR04", title= "Top Iso n_{jet}  (#Delta R=0.4)", nbins = 11, xmin = -0.5, xmax=10.5, noUnOvFlowbin = True))
# vars.append(variable(name = "Top_isolationNJetsdR06", title= "Top Iso n_{jet}  (#Delta R=0.6)", nbins = 11, xmin = -0.5, xmax=10.5, noUnOvFlowbin = True))
# vars.append(variable(name = "Top_isolationNJetsdR08", title= "Top Iso n_{jet}  (#Delta R=0.8)", nbins = 11, xmin = -0.5, xmax=10.5, noUnOvFlowbin = True))
# vars.append(variable(name = "Top_isolationNJetsdR12", title= "Top Iso n_{jet}  (#Delta R=1.2)", nbins = 11, xmin = -0.5, xmax=10.5, noUnOvFlowbin = True))


#  aggiungere plot per controllare la preselection dei fatjet
#  a bassa ed alto eta



######## 1D variables for histos
vars2D = []

# vars2D.append(variable2D(name = "nTightTopMixedVsnTightTopResolved", xname = "nTightTopMixed", yname = "nTightTopResolved", xtitle = "# of Top Mixed", ytitle = "# of Top Merged", nxbins = 6, xmin = -0.5, xmax = 5.5, nybins = 6, ymin = -0.5, ymax = 5.5))

################## December 2023    
nocut = ""
hemveto = "(isMC || (year != 2018) || (HEMVeto || run<319077.))" 
met_filters = "(Flag_goodVertices && Flag_globalSuperTightHalo2016Filter && Flag_HBHENoiseFilter && Flag_HBHENoiseIsoFilter && Flag_EcalDeadCellTriggerPrimitiveFilter && Flag_BadPFMuonFilter && Flag_ecalBadCalibFilter && Flag_eeBadScFilter)"
hlt_filters = "(HLT_PFMETNoMu120_PFMHTNoMu120_IDTight_PFHT60 || HLT_PFMETNoMu120_PFMHTNoMu120_IDTight || HLT_Ele32_WPTight_Gsf || HLT_Ele115_CaloIdVT_GsfTrkIdT || HLT_Photon200 || HLT_IsoMu24)"
hlt2_filters = "(HLT_PFMET120_PFMHT120_IDTight || HLT_PFMETNoMu120_PFMHTNoMu120_IDTight)"
hlt3_filters = "(HLT_PFMET140_PFMHT140_IDTight || HLT_PFMETNoMu140_PFMHTNoMu140_IDTight)"
metcut = "(MET_pt>250)"
hltmet_filters = "(HLT_PFMETNoMu120_PFMHTNoMu120_IDTight_PFHT60 || HLT_PFMETNoMu120_PFMHTNoMu120_IDTight)"
hltmu_filters = "(HLT_IsoMu24)"
################## January 2024
# TightMuon_Jets_minimumDistance      = "Muon_minDeltaR_fromGoodJets[TightMuon_idx[0]] >= 0.4"
# VetoMuon_Jets_minimumDistance       = "Muon_minDeltaR_fromGoodJets[VetoMuon_idx[0]] >= 0.4"
# TightElectron_Jets_minimumDistance  = "Electron_minDeltaR_fromGoodJets[TightElectron_idx[0]] >= 0.4"
# VetoElectron_Jets_minimumDistance   = "Electron_minDeltaR_fromGoodJets[VetoElectron_idx[0]] >= 0.4"
# singleLep   = "((nTightElectron == 1 && nVetoElectron == 1 && nTightMuon == 0 && nVetoMuon == 0 && " + TightElectron_Jets_minimumDistance + " && " + VetoElectron_Jets_minimumDistance + ")||(nTightElectron == 0 && nVetoElectron == 0 && nTightMuon == 1 && nVetoMuon == 1 && " + TightMuon_Jets_minimumDistance + " && " + VetoMuon_Jets_minimumDistance + "))"
# singleMu    = "(nTightElectron == 0 && nVetoElectron == 0 && nTightMuon == 1 && nVetoMuon == 1 && " + TightMuon_Jets_minimumDistance + " && " + VetoMuon_Jets_minimumDistance + ")"
# singleE     = "(nTightElectron == 1 && nVetoElectron == 1 && nTightMuon == 0 && nVetoMuon == 0 && " + TightElectron_Jets_minimumDistance + " && " + VetoElectron_Jets_minimumDistance + ")"
singleLep   = "((nTightElectron == 1 && nVetoElectron == 1 && nTightMuon == 0 && nVetoMuon == 0)||(nTightElectron == 0 && nVetoElectron == 0 && nTightMuon == 1 && nVetoMuon == 1))"
singleMu    = "(nTightElectron == 0 && nVetoElectron == 0 && nTightMuon == 1 && nVetoMuon == 1)"
singleE     = "(nTightElectron == 1 && nVetoElectron == 1 && nTightMuon == 0 && nVetoMuon == 0)"
SRPresel    = "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0"

regions = {
    # Naming convention: <Sel>[_<Type>][_<bTag>][_<TopWP>][_<Fwd>][_MET200]
    #   Sel    : SR = signal regions (0 lep, MinDelta_phi>0.6, b-tag, top T/XT/TorXT or no top requirement)
    #            VR = validation regions (same cuts as SR, top L)
    #            CR_AH (ttbar all-hadronic CR), CR_SL (ttbar semileptonic CR), CR_WJ (W+jets CR), CR_ZJ (Z+jets CR), STnonTTbar, btagSFcheck
    #   Type   : RE / MI / ME = Resolved / Mixed / Merged top (EventTopCategory of that type); absent = all types
    #   bTag   : BL / BT = b-tag Loose / Tight WP; absent = Medium WP
    #            (>=1 b-jet in SR, VR, CR_AH, CR_SL; 0 b-jets in CR_WJ, CR_ZJ; STnonTTbar: exactly 1 Loose b-jet, Medium)
    #   TopWP  : EventTopCategory 1-3 XT (extra tight), 4-6 T (tight but not XT), 7-9 L (loose but not tight),
    #            TorXT = T or XT (1-6); absent = no requirement on EventTopCategory (1-10)
    #   Fwd    : 0F / 1F = nForwardJet==0 / nForwardJet>=1; absent = inclusive
    #   MET    : absent = PuppiMET_T1_pt_nominal>250; MET200 = PuppiMET_T1_pt_nominal>200


    ### Signal Regions (MET>250) ###
    "SR_BL"                    : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0",
    "SR_BL_0F"                 : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet==0",
    "SR_BL_1F"                 : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet>0",
    "SR_BL_T"                  : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory>=4 && EventTopCategory<=6",
    "SR_BL_T_0F"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet==0 && EventTopCategory>=4 && EventTopCategory<=6",
    "SR_BL_T_1F"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet>0 && EventTopCategory>=4 && EventTopCategory<=6",
    "SR_RE_BL_T"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==4",
    "SR_RE_BL_T_0F"            : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==4 && nForwardJet==0",
    "SR_RE_BL_T_1F"            : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==4 && nForwardJet>0",
    "SR_MI_BL_T"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==5",
    "SR_MI_BL_T_0F"            : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==5 && nForwardJet==0",
    "SR_MI_BL_T_1F"            : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==5 && nForwardJet>0",
    "SR_ME_BL_T"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==6",
    "SR_ME_BL_T_0F"            : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==6 && nForwardJet==0",
    "SR_ME_BL_T_1F"            : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==6 && nForwardJet>0",
    "SR_BL_XT"                 : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory>=1 && EventTopCategory<=3",
    "SR_BL_XT_0F"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet==0 && EventTopCategory>=1 && EventTopCategory<=3",
    "SR_BL_XT_1F"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet>0 && EventTopCategory>=1 && EventTopCategory<=3",
    "SR_RE_BL_XT"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==1",
    "SR_RE_BL_XT_0F"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==1 && nForwardJet==0",
    "SR_RE_BL_XT_1F"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==1 && nForwardJet>0",
    "SR_MI_BL_XT"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==2",
    "SR_MI_BL_XT_0F"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==2 && nForwardJet==0",
    "SR_MI_BL_XT_1F"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==2 && nForwardJet>0",
    "SR_ME_BL_XT"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==3",
    "SR_ME_BL_XT_0F"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==3 && nForwardJet==0",
    "SR_ME_BL_XT_1F"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==3 && nForwardJet>0",
    "SR_BL_TorXT"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory>=1 && EventTopCategory<=6",
    "SR_BL_TorXT_0F"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet==0 && EventTopCategory>=1 && EventTopCategory<=6",
    "SR_BL_TorXT_1F"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet>0 && EventTopCategory>=1 && EventTopCategory<=6",
    "SR_RE_BL_TorXT"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==1 || EventTopCategory==4)",
    "SR_RE_BL_TorXT_0F"        : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==1 || EventTopCategory==4) && nForwardJet==0",
    "SR_RE_BL_TorXT_1F"        : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==1 || EventTopCategory==4) && nForwardJet>0",
    "SR_MI_BL_TorXT"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==2 || EventTopCategory==5)",
    "SR_MI_BL_TorXT_0F"        : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==2 || EventTopCategory==5) && nForwardJet==0",
    "SR_MI_BL_TorXT_1F"        : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==2 || EventTopCategory==5) && nForwardJet>0",
    "SR_ME_BL_TorXT"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==3 || EventTopCategory==6)",
    "SR_ME_BL_TorXT_0F"        : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==3 || EventTopCategory==6) && nForwardJet==0",
    "SR_ME_BL_TorXT_1F"        : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==3 || EventTopCategory==6) && nForwardJet>0",

    "SR"                       : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0",
    "SR_0F"                    : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet==0",
    "SR_1F"                    : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet>0",
    "SR_T"                     : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory>=4 && EventTopCategory<=6",
    "SR_T_0F"                  : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet==0 && EventTopCategory>=4 && EventTopCategory<=6",
    "SR_T_1F"                  : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet>0 && EventTopCategory>=4 && EventTopCategory<=6",
    "SR_RE_T"                  : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==4",
    "SR_RE_T_0F"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==4 && nForwardJet==0",
    "SR_RE_T_1F"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==4 && nForwardJet>0",
    "SR_MI_T"                  : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==5",
    "SR_MI_T_0F"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==5 && nForwardJet==0",
    "SR_MI_T_1F"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==5 && nForwardJet>0",
    "SR_ME_T"                  : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==6",
    "SR_ME_T_0F"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==6 && nForwardJet==0",
    "SR_ME_T_1F"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==6 && nForwardJet>0",
    "SR_XT"                    : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory>=1 && EventTopCategory<=3",
    "SR_XT_0F"                 : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet==0 && EventTopCategory>=1 && EventTopCategory<=3",
    "SR_XT_1F"                 : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet>0 && EventTopCategory>=1 && EventTopCategory<=3",
    "SR_RE_XT"                 : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==1",
    "SR_RE_XT_0F"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==1 && nForwardJet==0",
    "SR_RE_XT_1F"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==1 && nForwardJet>0",
    "SR_MI_XT"                 : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==2",
    "SR_MI_XT_0F"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==2 && nForwardJet==0",
    "SR_MI_XT_1F"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==2 && nForwardJet>0",
    "SR_ME_XT"                 : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==3",
    "SR_ME_XT_0F"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==3 && nForwardJet==0",
    "SR_ME_XT_1F"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==3 && nForwardJet>0",
    "SR_TorXT"                 : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory>=1 && EventTopCategory<=6",
    "SR_TorXT_0F"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet==0 && EventTopCategory>=1 && EventTopCategory<=6",
    "SR_TorXT_1F"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet>0 && EventTopCategory>=1 && EventTopCategory<=6",
    "SR_RE_TorXT"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==1 || EventTopCategory==4)",
    "SR_RE_TorXT_0F"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==1 || EventTopCategory==4) && nForwardJet==0",
    "SR_RE_TorXT_1F"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==1 || EventTopCategory==4) && nForwardJet>0",
    "SR_MI_TorXT"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==2 || EventTopCategory==5)",
    "SR_MI_TorXT_0F"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==2 || EventTopCategory==5) && nForwardJet==0",
    "SR_MI_TorXT_1F"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==2 || EventTopCategory==5) && nForwardJet>0",
    "SR_ME_TorXT"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==3 || EventTopCategory==6)",
    "SR_ME_TorXT_0F"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==3 || EventTopCategory==6) && nForwardJet==0",
    "SR_ME_TorXT_1F"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==3 || EventTopCategory==6) && nForwardJet>0",


    ### Signal Regions (MET>200) ###
    "SR_BL_MET200"             : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0",
    "SR_BL_0F_MET200"          : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet==0",
    "SR_BL_1F_MET200"          : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet>0",
    "SR_BL_T_MET200"           : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory>=4 && EventTopCategory<=6",
    "SR_BL_T_0F_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet==0 && EventTopCategory>=4 && EventTopCategory<=6",
    "SR_BL_T_1F_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet>0 && EventTopCategory>=4 && EventTopCategory<=6",
    "SR_RE_BL_T_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==4",
    "SR_RE_BL_T_0F_MET200"     : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==4 && nForwardJet==0",
    "SR_RE_BL_T_1F_MET200"     : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==4 && nForwardJet>0",
    "SR_MI_BL_T_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==5",
    "SR_MI_BL_T_0F_MET200"     : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==5 && nForwardJet==0",
    "SR_MI_BL_T_1F_MET200"     : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==5 && nForwardJet>0",
    "SR_ME_BL_T_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==6",
    "SR_ME_BL_T_0F_MET200"     : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==6 && nForwardJet==0",
    "SR_ME_BL_T_1F_MET200"     : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==6 && nForwardJet>0",
    "SR_BL_XT_MET200"          : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory>=1 && EventTopCategory<=3",
    "SR_BL_XT_0F_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet==0 && EventTopCategory>=1 && EventTopCategory<=3",
    "SR_BL_XT_1F_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet>0 && EventTopCategory>=1 && EventTopCategory<=3",
    "SR_RE_BL_XT_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==1",
    "SR_RE_BL_XT_0F_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==1 && nForwardJet==0",
    "SR_RE_BL_XT_1F_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==1 && nForwardJet>0",
    "SR_MI_BL_XT_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==2",
    "SR_MI_BL_XT_0F_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==2 && nForwardJet==0",
    "SR_MI_BL_XT_1F_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==2 && nForwardJet>0",
    "SR_ME_BL_XT_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==3",
    "SR_ME_BL_XT_0F_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==3 && nForwardJet==0",
    "SR_ME_BL_XT_1F_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==3 && nForwardJet>0",
    "SR_BL_TorXT_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory>=1 && EventTopCategory<=6",
    "SR_BL_TorXT_0F_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet==0 && EventTopCategory>=1 && EventTopCategory<=6",
    "SR_BL_TorXT_1F_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet>0 && EventTopCategory>=1 && EventTopCategory<=6",
    "SR_RE_BL_TorXT_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==1 || EventTopCategory==4)",
    "SR_RE_BL_TorXT_0F_MET200" : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==1 || EventTopCategory==4) && nForwardJet==0",
    "SR_RE_BL_TorXT_1F_MET200" : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==1 || EventTopCategory==4) && nForwardJet>0",
    "SR_MI_BL_TorXT_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==2 || EventTopCategory==5)",
    "SR_MI_BL_TorXT_0F_MET200" : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==2 || EventTopCategory==5) && nForwardJet==0",
    "SR_MI_BL_TorXT_1F_MET200" : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==2 || EventTopCategory==5) && nForwardJet>0",
    "SR_ME_BL_TorXT_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==3 || EventTopCategory==6)",
    "SR_ME_BL_TorXT_0F_MET200" : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==3 || EventTopCategory==6) && nForwardJet==0",
    "SR_ME_BL_TorXT_1F_MET200" : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && (EventTopCategory==3 || EventTopCategory==6) && nForwardJet>0",

    "SR_MET200"                : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0",
    "SR_0F_MET200"             : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet==0",
    "SR_1F_MET200"             : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet>0",
    "SR_T_MET200"              : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory>=4 && EventTopCategory<=6",
    "SR_T_0F_MET200"           : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet==0 && EventTopCategory>=4 && EventTopCategory<=6",
    "SR_T_1F_MET200"           : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet>0 && EventTopCategory>=4 && EventTopCategory<=6",
    "SR_RE_T_MET200"           : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==4",
    "SR_RE_T_0F_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==4 && nForwardJet==0",
    "SR_RE_T_1F_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==4 && nForwardJet>0",
    "SR_MI_T_MET200"           : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==5",
    "SR_MI_T_0F_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==5 && nForwardJet==0",
    "SR_MI_T_1F_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==5 && nForwardJet>0",
    "SR_ME_T_MET200"           : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==6",
    "SR_ME_T_0F_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==6 && nForwardJet==0",
    "SR_ME_T_1F_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==6 && nForwardJet>0",
    "SR_XT_MET200"             : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory>=1 && EventTopCategory<=3",
    "SR_XT_0F_MET200"          : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet==0 && EventTopCategory>=1 && EventTopCategory<=3",
    "SR_XT_1F_MET200"          : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet>0 && EventTopCategory>=1 && EventTopCategory<=3",
    "SR_RE_XT_MET200"          : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==1",
    "SR_RE_XT_0F_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==1 && nForwardJet==0",
    "SR_RE_XT_1F_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==1 && nForwardJet>0",
    "SR_MI_XT_MET200"          : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==2",
    "SR_MI_XT_0F_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==2 && nForwardJet==0",
    "SR_MI_XT_1F_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==2 && nForwardJet>0",
    "SR_ME_XT_MET200"          : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==3",
    "SR_ME_XT_0F_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==3 && nForwardJet==0",
    "SR_ME_XT_1F_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==3 && nForwardJet>0",
    "SR_TorXT_MET200"          : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory>=1 && EventTopCategory<=6",
    "SR_TorXT_0F_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet==0 && EventTopCategory>=1 && EventTopCategory<=6",
    "SR_TorXT_1F_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet>0 && EventTopCategory>=1 && EventTopCategory<=6",
    "SR_RE_TorXT_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==1 || EventTopCategory==4)",
    "SR_RE_TorXT_0F_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==1 || EventTopCategory==4) && nForwardJet==0",
    "SR_RE_TorXT_1F_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==1 || EventTopCategory==4) && nForwardJet>0",
    "SR_MI_TorXT_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==2 || EventTopCategory==5)",
    "SR_MI_TorXT_0F_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==2 || EventTopCategory==5) && nForwardJet==0",
    "SR_MI_TorXT_1F_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==2 || EventTopCategory==5) && nForwardJet>0",
    "SR_ME_TorXT_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==3 || EventTopCategory==6)",
    "SR_ME_TorXT_0F_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==3 || EventTopCategory==6) && nForwardJet==0",
    "SR_ME_TorXT_1F_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && (EventTopCategory==3 || EventTopCategory==6) && nForwardJet>0",


    ### Validation Regions (MET>250) ###
    "VR_BL_L"                  : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory>=7 && EventTopCategory<=9",
    "VR_BL_L_0F"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet==0 && EventTopCategory>=7 && EventTopCategory<=9",
    "VR_BL_L_1F"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet>0 && EventTopCategory>=7 && EventTopCategory<=9",
    "VR_RE_BL_L"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==7",
    "VR_RE_BL_L_0F"            : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet==0 && EventTopCategory==7",
    "VR_RE_BL_L_1F"            : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet>0 && EventTopCategory==7",
    "VR_MI_BL_L"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==8",
    "VR_MI_BL_L_0F"            : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet==0 && EventTopCategory==8",
    "VR_MI_BL_L_1F"            : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet>0 && EventTopCategory==8",
    "VR_ME_BL_L"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==9",
    "VR_ME_BL_L_0F"            : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet==0 && EventTopCategory==9",
    "VR_ME_BL_L_1F"            : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet>0 && EventTopCategory==9",

    "VR_L"                     : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory>=7 && EventTopCategory<=9",
    "VR_L_0F"                  : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet==0 && EventTopCategory>=7 && EventTopCategory<=9",
    "VR_L_1F"                  : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet>0 && EventTopCategory>=7 && EventTopCategory<=9",
    "VR_RE_L"                  : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==7",
    "VR_RE_L_0F"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet==0 && EventTopCategory==7",
    "VR_RE_L_1F"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet>0 && EventTopCategory==7",
    "VR_MI_L"                  : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==8",
    "VR_MI_L_0F"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet==0 && EventTopCategory==8",
    "VR_MI_L_1F"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet>0 && EventTopCategory==8",
    "VR_ME_L"                  : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==9",
    "VR_ME_L_0F"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet==0 && EventTopCategory==9",
    "VR_ME_L_1F"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet>0 && EventTopCategory==9",


    ### Validation Regions (MET>200) ###
    "VR_BL_L_MET200"           : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory>=7 && EventTopCategory<=9",
    "VR_BL_L_0F_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet==0 && EventTopCategory>=7 && EventTopCategory<=9",
    "VR_BL_L_1F_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet>0 && EventTopCategory>=7 && EventTopCategory<=9",
    "VR_RE_BL_L_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==7",
    "VR_RE_BL_L_0F_MET200"     : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet==0 && EventTopCategory==7",
    "VR_RE_BL_L_1F_MET200"     : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet>0 && EventTopCategory==7",
    "VR_MI_BL_L_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==8",
    "VR_MI_BL_L_0F_MET200"     : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet==0 && EventTopCategory==8",
    "VR_MI_BL_L_1F_MET200"     : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet>0 && EventTopCategory==8",
    "VR_ME_BL_L_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && EventTopCategory==9",
    "VR_ME_BL_L_0F_MET200"     : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet==0 && EventTopCategory==9",
    "VR_ME_BL_L_1F_MET200"     : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0 && nForwardJet>0 && EventTopCategory==9",

    "VR_L_MET200"              : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory>=7 && EventTopCategory<=9",
    "VR_L_0F_MET200"           : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet==0 && EventTopCategory>=7 && EventTopCategory<=9",
    "VR_L_1F_MET200"           : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet>0 && EventTopCategory>=7 && EventTopCategory<=9",
    "VR_RE_L_MET200"           : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==7",
    "VR_RE_L_0F_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet==0 && EventTopCategory==7",
    "VR_RE_L_1F_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet>0 && EventTopCategory==7",
    "VR_MI_L_MET200"           : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==8",
    "VR_MI_L_0F_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet==0 && EventTopCategory==8",
    "VR_MI_L_1F_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet>0 && EventTopCategory==8",
    "VR_ME_L_MET200"           : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && EventTopCategory==9",
    "VR_ME_L_0F_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet==0 && EventTopCategory==9",
    "VR_ME_L_1F_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagMedium>0 && nForwardJet>0 && EventTopCategory==9",


    ### Control Regions (MET>250) ###
    "CR_AH_BL"                 : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose > 0",
    "CR_AH_BL_T"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose > 0 && EventTopCategory>=4 && EventTopCategory<=6",
    "CR_AH_BL_XT"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose > 0 && EventTopCategory>=1 && EventTopCategory<=3",
    "CR_AH_BL_TorXT"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose > 0 && EventTopCategory>=1 && EventTopCategory<=6",
    "CR_AH_BL_L"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose > 0 && EventTopCategory>=7 && EventTopCategory<=9",
    "CR_AH"                    : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium > 0",
    "CR_AH_T"                  : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium > 0 && EventTopCategory>=4 && EventTopCategory<=6",
    "CR_AH_XT"                 : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium > 0 && EventTopCategory>=1 && EventTopCategory<=3",
    "CR_AH_TorXT"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium > 0 && EventTopCategory>=1 && EventTopCategory<=6",
    "CR_AH_L"                  : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium > 0 && EventTopCategory>=7 && EventTopCategory<=9",
    "CR_AH_BT"                 : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagTight > 0",

    "CR_SL_BL"                 : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nJetBtagLoose > 0",
    "CR_SL_BL_T"               : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nJetBtagLoose > 0 && EventTopCategory>=4 && EventTopCategory<=6",
    "CR_SL_BL_XT"              : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nJetBtagLoose > 0 && EventTopCategory>=1 && EventTopCategory<=3",
    "CR_SL_BL_TorXT"           : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nJetBtagLoose > 0 && EventTopCategory>=1 && EventTopCategory<=6",
    "CR_SL_BL_L"               : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nJetBtagLoose > 0 && EventTopCategory>=7 && EventTopCategory<=9",
    "CR_SL"                    : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nJetBtagMedium > 0",
    "CR_SL_T"                  : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nJetBtagMedium > 0 && EventTopCategory>=4 && EventTopCategory<=6",
    "CR_SL_XT"                 : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nJetBtagMedium > 0 && EventTopCategory>=1 && EventTopCategory<=3",
    "CR_SL_TorXT"              : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nJetBtagMedium > 0 && EventTopCategory>=1 && EventTopCategory<=6",
    "CR_SL_L"                  : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nJetBtagMedium > 0 && EventTopCategory>=7 && EventTopCategory<=9",
    "CR_SL_BT"                 : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nJetBtagTight > 0",

    "CR_WJ_BL"                 : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagLoose == 0",
    "CR_WJ_BL_T"               : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagLoose == 0 && EventTopCategory>=4 && EventTopCategory<=6",
    "CR_WJ_BL_XT"              : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagLoose == 0 && EventTopCategory>=1 && EventTopCategory<=3",
    "CR_WJ_BL_TorXT"           : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagLoose == 0 && EventTopCategory>=1 && EventTopCategory<=6",
    "CR_WJ_BL_L"               : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagLoose == 0 && EventTopCategory>=7 && EventTopCategory<=9",
    "CR_WJ"                    : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagMedium == 0",
    "CR_WJ_T"                  : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagMedium == 0 && EventTopCategory>=4 && EventTopCategory<=6",
    "CR_WJ_XT"                 : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagMedium == 0 && EventTopCategory>=1 && EventTopCategory<=3",
    "CR_WJ_TorXT"              : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagMedium == 0 && EventTopCategory>=1 && EventTopCategory<=6",
    "CR_WJ_L"                  : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagMedium == 0 && EventTopCategory>=7 && EventTopCategory<=9",
    "CR_WJ_BT"                 : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagTight == 0",

    "CR_ZJ_BL"                 : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose==0",
    "CR_ZJ_BL_T"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose==0 && EventTopCategory>=4 && EventTopCategory<=6",
    "CR_ZJ_BL_XT"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose==0 && EventTopCategory>=1 && EventTopCategory<=3",
    "CR_ZJ_BL_TorXT"           : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose==0 && EventTopCategory>=1 && EventTopCategory<=6",
    "CR_ZJ_BL_L"               : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose==0 && EventTopCategory>=7 && EventTopCategory<=9",
    "CR_ZJ"                    : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium==0",
    "CR_ZJ_T"                  : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium==0 && EventTopCategory>=4 && EventTopCategory<=6",
    "CR_ZJ_XT"                 : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium==0 && EventTopCategory>=1 && EventTopCategory<=3",
    "CR_ZJ_TorXT"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium==0 && EventTopCategory>=1 && EventTopCategory<=6",
    "CR_ZJ_L"                  : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium==0 && EventTopCategory>=7 && EventTopCategory<=9",
    "CR_ZJ_BT"                 : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagTight==0",

    # "STnonTTbar_T"             : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && (nJetBtagMedium==1 && nJetBtagLoose==1) && EventTopCategory>=4 && EventTopCategory<=6",
    # "STnonTTbar_XT"            : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && (nJetBtagMedium==1 && nJetBtagLoose==1) && EventTopCategory>=1 && EventTopCategory<=3",
    # "STnonTTbar_TorXT"         : "PuppiMET_T1_pt_nominal>250 && " + singleLep + " && (nJetBtagMedium==1 && nJetBtagLoose==1) && EventTopCategory>=1 && EventTopCategory<=6",

    # "btagSFcheck"              : "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon==0)",


    ### Control Regions (MET>200) ###
    "CR_AH_BL_MET200"          : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose > 0",
    "CR_AH_BL_T_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose > 0 && EventTopCategory>=4 && EventTopCategory<=6",
    "CR_AH_BL_XT_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose > 0 && EventTopCategory>=1 && EventTopCategory<=3",
    "CR_AH_BL_TorXT_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose > 0 && EventTopCategory>=1 && EventTopCategory<=6",
    "CR_AH_BL_L_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose > 0 && EventTopCategory>=7 && EventTopCategory<=9",
    "CR_AH_MET200"             : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium > 0",
    "CR_AH_T_MET200"           : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium > 0 && EventTopCategory>=4 && EventTopCategory<=6",
    "CR_AH_XT_MET200"          : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium > 0 && EventTopCategory>=1 && EventTopCategory<=3",
    "CR_AH_TorXT_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium > 0 && EventTopCategory>=1 && EventTopCategory<=6",
    "CR_AH_L_MET200"           : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium > 0 && EventTopCategory>=7 && EventTopCategory<=9",
    "CR_AH_BT_MET200"          : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi<0.6 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagTight > 0",

    "CR_SL_BL_MET200"          : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nJetBtagLoose > 0",
    "CR_SL_BL_T_MET200"        : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nJetBtagLoose > 0 && EventTopCategory>=4 && EventTopCategory<=6",
    "CR_SL_BL_XT_MET200"       : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nJetBtagLoose > 0 && EventTopCategory>=1 && EventTopCategory<=3",
    "CR_SL_BL_TorXT_MET200"    : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nJetBtagLoose > 0 && EventTopCategory>=1 && EventTopCategory<=6",
    "CR_SL_BL_L_MET200"        : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nJetBtagLoose > 0 && EventTopCategory>=7 && EventTopCategory<=9",
    "CR_SL_MET200"             : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nJetBtagMedium > 0",
    "CR_SL_T_MET200"           : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nJetBtagMedium > 0 && EventTopCategory>=4 && EventTopCategory<=6",
    "CR_SL_XT_MET200"          : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nJetBtagMedium > 0 && EventTopCategory>=1 && EventTopCategory<=3",
    "CR_SL_TorXT_MET200"       : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nJetBtagMedium > 0 && EventTopCategory>=1 && EventTopCategory<=6",
    "CR_SL_L_MET200"           : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nJetBtagMedium > 0 && EventTopCategory>=7 && EventTopCategory<=9",
    "CR_SL_BT_MET200"          : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nJetBtagTight > 0",

    "CR_WJ_BL_MET200"          : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagLoose == 0",
    "CR_WJ_BL_T_MET200"        : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagLoose == 0 && EventTopCategory>=4 && EventTopCategory<=6",
    "CR_WJ_BL_XT_MET200"       : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagLoose == 0 && EventTopCategory>=1 && EventTopCategory<=3",
    "CR_WJ_BL_TorXT_MET200"    : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagLoose == 0 && EventTopCategory>=1 && EventTopCategory<=6",
    "CR_WJ_BL_L_MET200"        : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagLoose == 0 && EventTopCategory>=7 && EventTopCategory<=9",
    "CR_WJ_MET200"             : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagMedium == 0",
    "CR_WJ_T_MET200"           : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagMedium == 0 && EventTopCategory>=4 && EventTopCategory<=6",
    "CR_WJ_XT_MET200"          : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagMedium == 0 && EventTopCategory>=1 && EventTopCategory<=3",
    "CR_WJ_TorXT_MET200"       : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagMedium == 0 && EventTopCategory>=1 && EventTopCategory<=6",
    "CR_WJ_L_MET200"           : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagMedium == 0 && EventTopCategory>=7 && EventTopCategory<=9",
    "CR_WJ_BT_MET200"          : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && nGoodJet>=3 && MT<=140 && nJetBtagTight == 0",

    "CR_ZJ_BL_MET200"          : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose==0",
    "CR_ZJ_BL_T_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose==0 && EventTopCategory>=4 && EventTopCategory<=6",
    "CR_ZJ_BL_XT_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose==0 && EventTopCategory>=1 && EventTopCategory<=3",
    "CR_ZJ_BL_TorXT_MET200"    : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose==0 && EventTopCategory>=1 && EventTopCategory<=6",
    "CR_ZJ_BL_L_MET200"        : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagLoose==0 && EventTopCategory>=7 && EventTopCategory<=9",
    "CR_ZJ_MET200"             : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium==0",
    "CR_ZJ_T_MET200"           : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium==0 && EventTopCategory>=4 && EventTopCategory<=6",
    "CR_ZJ_XT_MET200"          : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium==0 && EventTopCategory>=1 && EventTopCategory<=3",
    "CR_ZJ_TorXT_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium==0 && EventTopCategory>=1 && EventTopCategory<=6",
    "CR_ZJ_L_MET200"           : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagMedium==0 && EventTopCategory>=7 && EventTopCategory<=9",
    "CR_ZJ_BT_MET200"          : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>2.5 && (nVetoMuon+nVetoElectron) == 0 && nJetBtagTight==0",

    # "STnonTTbar_T_MET200"      : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && (nJetBtagMedium==1 && nJetBtagLoose==1) && EventTopCategory>=4 && EventTopCategory<=6",
    # "STnonTTbar_XT_MET200"     : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && (nJetBtagMedium==1 && nJetBtagLoose==1) && EventTopCategory>=1 && EventTopCategory<=3",
    # "STnonTTbar_TorXT_MET200"  : "PuppiMET_T1_pt_nominal>200 && " + singleLep + " && (nJetBtagMedium==1 && nJetBtagLoose==1) && EventTopCategory>=1 && EventTopCategory<=6",

    # "btagSFcheck_MET200"       : "PuppiMET_T1_pt_nominal>200 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon==0)",
}
