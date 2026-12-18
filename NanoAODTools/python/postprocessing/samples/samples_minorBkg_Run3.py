import ROOT
import os
# the sample class and the 2024 samples (already processed) from the 2024 file
from PhysicsTools.NanoAODTools.postprocessing.samples.samples_minorBkg_2024 import sample
from PhysicsTools.NanoAODTools.postprocessing.samples.samples_minorBkg_2024 import samples_dict_minor_bkg_2024

path = os.path.dirname(os.path.abspath(__file__))

# Dominant minor backgrounds (ttZ and diboson) for all the Run 3 eras: 2022, 2022EE, 2023, 2023postBPix, 2024.
# Samples chosen from the 2024 study (minor backgrounds / main ones, b-tag Medium, Dec 2026), the ones with Z->nunu or W->lnu + V->qq:
#   ttZ:     TTZ_ZtoNuNu (83% of ttZ in SR, 95% for MT_T > 1200 GeV), TTZ_ZtoQQ (15% in SR, about half of ttZ in CR_AH, CR_SL, CR_WJ)
#   diboson: WZ_2Nu2Q (24% in SR, 44% for MT_T > 1200 GeV in SR_TorXT), ZZ_2Nu2Q (26%, 21%), WW_LNu2Q (19%, 12%), WZ_LNu2Q (17%, 10%),
#            WZ_L3Nu (9%, 10%)
#   together 98-99% of ttZ and 95-97% of the diboson in SR (79-87% of the diboson in CR_SL, CR_WJ: WW_2L2Nu not included)
# Same structure as samples_minorBkg_2024.py: one aggregate per process (<process>_<era>), whose components have process = "<process>_<era>"
# (needed by getoutputs.py); for 2022-2023 the aggregates have only the dominant samples above. 2024: the objects of samples_minorBkg_2024.py
# (not redefined; its aggregates TTZ_2024, WW_2024, WZ_2024, ZZ_2024 have all the components). No unix_code (not used), as in the 2024 file.
# year / EE as in samples.py: 2022 (2022, 0), 2022EE (2022, 1), 2023 (2023, 0), 2023postBPix (2023, 1).
#
# Cross sections (13.6 TeV, the same for every era) from FLAF (HH->bbtautau): config/crossSections13p6TeV.yaml, as in the 2024 file.
# WZ_L3Nu and WZ_2Nu2Q (not in FLAF): generator cross section from GenXSecAnalyzer (CMSSW_15_0_9, 2 MiniAOD files per sample, Dec 14 2026),
#   the same in RunIII2024Summer24 and Run3Summer22: 3.077 +- 0.001 pb and 6.393 +- 0.002 pb. The same method gives exactly the FLAF/XSDB
#   values of the powheg references WZtoLNu2Q (15.87) and ZZto2Nu2Q (4.826). The derivation from WZtoLNu2Q with ratios of branching
#   ratios (used in samples_minorBkg_2024.py: 4.540 and 9.353 pb) is 47% too high: WZtoLNu2Q is not WZ * BR (e.g. gamma*->qq, generator cuts).
# NanoAOD versions: v12 for 2022, 2022EE, 2023, 2023postBPix (Run3Summer22/22EE/23/23BPix NanoAODv12), v15 for 2024 (RunIII2024Summer24NanoAODv15).
# DAS names from FLAF config/Run3_<era>/datasets.yaml; WZ_L3Nu and WZ_2Nu2Q 2022-2023 (not in FLAF) from DAS (dasgoclient, Dec 14 2026),
# one dataset per era. All the datasets VALID on DAS.
# 2022, 2022EE: WWtoLNu2Q, WZtoLNu2Q, ZZto2Nu2Q have a nominal and an ext1 sample (FLAF uses both) with the same number of events within 2%.
#        Only ext1 is used, as for TT_2022 in samples.py: the normalization is per sample (sigma / sum of the generator weights of the sample),
#        so two components of the same process would count the cross section twice. ext1 has more and smaller files (e.g. WWtoLNu2Q 2022:
#        26.6M events in 300 files against 27.3M in 70), so shorter step-1 jobs (one file per job). The non-ext name is in the comment.

#################################################################### 2022 (Run3Summer22NanoAODv12) ####################################################################
TTZ_ZtoNuNu_2022         = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_ZtoNuNu_2022")
TTZ_ZtoNuNu_2022.sigma   = 0.1638 #pb FLAF crossSections13p6TeV.yaml: XSDB TTNuNu amcatnlo
TTZ_ZtoNuNu_2022.year    = 2022
TTZ_ZtoNuNu_2022.dataset = "/TTNuNu_TuneCP5_13p6TeV_amcatnlo-pythia8/Run3Summer22NanoAODv12-130X_mcRun3_2022_realistic_v5-v2/NANOAODSIM"
TTZ_ZtoNuNu_2022.process = "TTZ_2022"
TTZ_ZtoNuNu_2022.EE      = 0

TTZ_ZtoQQ_2022         = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_ZtoQQ_2022")
TTZ_ZtoQQ_2022.sigma   = 0.6603 #pb FLAF crossSections13p6TeV.yaml: XSDB TTZ-ZtoQQ-1Jets amcatnloFXFX
TTZ_ZtoQQ_2022.year    = 2022
TTZ_ZtoQQ_2022.dataset = "/TTZ-ZtoQQ-1Jets_TuneCP5_13p6TeV_amcatnloFXFX-pythia8/Run3Summer22NanoAODv12-130X_mcRun3_2022_realistic_v5-v2/NANOAODSIM"
TTZ_ZtoQQ_2022.process = "TTZ_2022"
TTZ_ZtoQQ_2022.EE      = 0

WW_LNu2Q_2022         = sample(ROOT.kCyan+2, 1, 1001, "WW", "WW_LNu2Q_2022")
WW_LNu2Q_2022.sigma   = 48.94 #pb FLAF crossSections13p6TeV.yaml: XSDB WWtoLNu2Q powheg
WW_LNu2Q_2022.year    = 2022
WW_LNu2Q_2022.dataset = "/WWtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer22NanoAODv12-130X_mcRun3_2022_realistic_v5_ext1-v2/NANOAODSIM" # ext1; also /WWtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer22NanoAODv12-130X_mcRun3_2022_realistic_v5-v2/NANOAODSIM (not used, see the header)
WW_LNu2Q_2022.process = "WW_2022"
WW_LNu2Q_2022.EE      = 0

WZ_LNu2Q_2022         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_LNu2Q_2022")
WZ_LNu2Q_2022.sigma   = 15.87 #pb FLAF crossSections13p6TeV.yaml: XSDB WZtoLNu2Q powheg
WZ_LNu2Q_2022.year    = 2022
WZ_LNu2Q_2022.dataset = "/WZtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer22NanoAODv12-130X_mcRun3_2022_realistic_v5_ext1-v2/NANOAODSIM" # ext1; also /WZtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer22NanoAODv12-130X_mcRun3_2022_realistic_v5-v2/NANOAODSIM (not used, see the header)
WZ_LNu2Q_2022.process = "WZ_2022"
WZ_LNu2Q_2022.EE      = 0

WZ_L3Nu_2022         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_L3Nu_2022")
WZ_L3Nu_2022.sigma   = 3.077 #pb not in FLAF: GenXSecAnalyzer on the MiniAOD (2022 and 2024, same value), see the header
WZ_L3Nu_2022.year    = 2022
WZ_L3Nu_2022.dataset = "/WZtoL3Nu_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer22NanoAODv12-130X_mcRun3_2022_realistic_v5-v2/NANOAODSIM"
WZ_L3Nu_2022.process = "WZ_2022"
WZ_L3Nu_2022.EE      = 0

WZ_2Nu2Q_2022         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_2Nu2Q_2022")
WZ_2Nu2Q_2022.sigma   = 6.393 #pb not in FLAF: GenXSecAnalyzer on the MiniAOD (2022 and 2024, same value), see the header
WZ_2Nu2Q_2022.year    = 2022
WZ_2Nu2Q_2022.dataset = "/WZto2Nu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer22NanoAODv12-130X_mcRun3_2022_realistic_v5-v2/NANOAODSIM"
WZ_2Nu2Q_2022.process = "WZ_2022"
WZ_2Nu2Q_2022.EE      = 0

ZZ_2Nu2Q_2022         = sample(ROOT.kTeal+3, 1, 1001, "ZZ", "ZZ_2Nu2Q_2022")
ZZ_2Nu2Q_2022.sigma   = 4.826 #pb FLAF crossSections13p6TeV.yaml: XSDB ZZto2Nu2Q powheg
ZZ_2Nu2Q_2022.year    = 2022
ZZ_2Nu2Q_2022.dataset = "/ZZto2Nu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer22NanoAODv12-130X_mcRun3_2022_realistic_v5_ext1-v2/NANOAODSIM" # ext1; also /ZZto2Nu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer22NanoAODv12-130X_mcRun3_2022_realistic_v5-v2/NANOAODSIM (not used, see the header)
ZZ_2Nu2Q_2022.process = "ZZ_2022"
ZZ_2Nu2Q_2022.EE      = 0

TTZ_2022            = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_2022")
TTZ_2022.year       = 2022
TTZ_2022.components = [
                        TTZ_ZtoNuNu_2022,
                        TTZ_ZtoQQ_2022,
                      ]

WW_2022            = sample(ROOT.kCyan+2, 1, 1001, "WW", "WW_2022")
WW_2022.year       = 2022
WW_2022.components = [
                        WW_LNu2Q_2022,
                      ]

WZ_2022            = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_2022")
WZ_2022.year       = 2022
WZ_2022.components = [
                        WZ_LNu2Q_2022,
                        WZ_L3Nu_2022,
                        WZ_2Nu2Q_2022,
                      ]

ZZ_2022            = sample(ROOT.kTeal+3, 1, 1001, "ZZ", "ZZ_2022")
ZZ_2022.year       = 2022
ZZ_2022.components = [
                        ZZ_2Nu2Q_2022,
                      ]


#################################################################### 2022EE (Run3Summer22EENanoAODv12) ####################################################################
TTZ_ZtoNuNu_2022EE         = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_ZtoNuNu_2022EE")
TTZ_ZtoNuNu_2022EE.sigma   = 0.1638 #pb FLAF crossSections13p6TeV.yaml: XSDB TTNuNu amcatnlo
TTZ_ZtoNuNu_2022EE.year    = 2022
TTZ_ZtoNuNu_2022EE.dataset = "/TTNuNu_TuneCP5_13p6TeV_amcatnlo-pythia8/Run3Summer22EENanoAODv12-130X_mcRun3_2022_realistic_postEE_v6-v2/NANOAODSIM"
TTZ_ZtoNuNu_2022EE.process = "TTZ_2022EE"
TTZ_ZtoNuNu_2022EE.EE      = 1

TTZ_ZtoQQ_2022EE         = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_ZtoQQ_2022EE")
TTZ_ZtoQQ_2022EE.sigma   = 0.6603 #pb FLAF crossSections13p6TeV.yaml: XSDB TTZ-ZtoQQ-1Jets amcatnloFXFX
TTZ_ZtoQQ_2022EE.year    = 2022
TTZ_ZtoQQ_2022EE.dataset = "/TTZ-ZtoQQ-1Jets_TuneCP5_13p6TeV_amcatnloFXFX-pythia8/Run3Summer22EENanoAODv12-130X_mcRun3_2022_realistic_postEE_v6-v2/NANOAODSIM"
TTZ_ZtoQQ_2022EE.process = "TTZ_2022EE"
TTZ_ZtoQQ_2022EE.EE      = 1

WW_LNu2Q_2022EE         = sample(ROOT.kCyan+2, 1, 1001, "WW", "WW_LNu2Q_2022EE")
WW_LNu2Q_2022EE.sigma   = 48.94 #pb FLAF crossSections13p6TeV.yaml: XSDB WWtoLNu2Q powheg
WW_LNu2Q_2022EE.year    = 2022
WW_LNu2Q_2022EE.dataset = "/WWtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer22EENanoAODv12-130X_mcRun3_2022_realistic_postEE_v6_ext1-v2/NANOAODSIM" # ext1; also /WWtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer22EENanoAODv12-130X_mcRun3_2022_realistic_postEE_v6-v2/NANOAODSIM (not used, see the header)
WW_LNu2Q_2022EE.process = "WW_2022EE"
WW_LNu2Q_2022EE.EE      = 1

WZ_LNu2Q_2022EE         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_LNu2Q_2022EE")
WZ_LNu2Q_2022EE.sigma   = 15.87 #pb FLAF crossSections13p6TeV.yaml: XSDB WZtoLNu2Q powheg
WZ_LNu2Q_2022EE.year    = 2022
WZ_LNu2Q_2022EE.dataset = "/WZtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer22EENanoAODv12-130X_mcRun3_2022_realistic_postEE_v6_ext1-v2/NANOAODSIM" # ext1; also /WZtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer22EENanoAODv12-130X_mcRun3_2022_realistic_postEE_v6-v2/NANOAODSIM (not used, see the header)
WZ_LNu2Q_2022EE.process = "WZ_2022EE"
WZ_LNu2Q_2022EE.EE      = 1

WZ_L3Nu_2022EE         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_L3Nu_2022EE")
WZ_L3Nu_2022EE.sigma   = 3.077 #pb not in FLAF: GenXSecAnalyzer on the MiniAOD (2022 and 2024, same value), see the header
WZ_L3Nu_2022EE.year    = 2022
WZ_L3Nu_2022EE.dataset = "/WZtoL3Nu_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer22EENanoAODv12-130X_mcRun3_2022_realistic_postEE_v6-v2/NANOAODSIM"
WZ_L3Nu_2022EE.process = "WZ_2022EE"
WZ_L3Nu_2022EE.EE      = 1

WZ_2Nu2Q_2022EE         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_2Nu2Q_2022EE")
WZ_2Nu2Q_2022EE.sigma   = 6.393 #pb not in FLAF: GenXSecAnalyzer on the MiniAOD (2022 and 2024, same value), see the header
WZ_2Nu2Q_2022EE.year    = 2022
WZ_2Nu2Q_2022EE.dataset = "/WZto2Nu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer22EENanoAODv12-130X_mcRun3_2022_realistic_postEE_v6-v2/NANOAODSIM"
WZ_2Nu2Q_2022EE.process = "WZ_2022EE"
WZ_2Nu2Q_2022EE.EE      = 1

ZZ_2Nu2Q_2022EE         = sample(ROOT.kTeal+3, 1, 1001, "ZZ", "ZZ_2Nu2Q_2022EE")
ZZ_2Nu2Q_2022EE.sigma   = 4.826 #pb FLAF crossSections13p6TeV.yaml: XSDB ZZto2Nu2Q powheg
ZZ_2Nu2Q_2022EE.year    = 2022
ZZ_2Nu2Q_2022EE.dataset = "/ZZto2Nu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer22EENanoAODv12-130X_mcRun3_2022_realistic_postEE_v6_ext1-v2/NANOAODSIM" # ext1; also /ZZto2Nu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer22EENanoAODv12-130X_mcRun3_2022_realistic_postEE_v6-v2/NANOAODSIM (not used, see the header)
ZZ_2Nu2Q_2022EE.process = "ZZ_2022EE"
ZZ_2Nu2Q_2022EE.EE      = 1

TTZ_2022EE            = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_2022EE")
TTZ_2022EE.year       = 2022
TTZ_2022EE.components = [
                        TTZ_ZtoNuNu_2022EE,
                        TTZ_ZtoQQ_2022EE,
                      ]

WW_2022EE            = sample(ROOT.kCyan+2, 1, 1001, "WW", "WW_2022EE")
WW_2022EE.year       = 2022
WW_2022EE.components = [
                        WW_LNu2Q_2022EE,
                      ]

WZ_2022EE            = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_2022EE")
WZ_2022EE.year       = 2022
WZ_2022EE.components = [
                        WZ_LNu2Q_2022EE,
                        WZ_L3Nu_2022EE,
                        WZ_2Nu2Q_2022EE,
                      ]

ZZ_2022EE            = sample(ROOT.kTeal+3, 1, 1001, "ZZ", "ZZ_2022EE")
ZZ_2022EE.year       = 2022
ZZ_2022EE.components = [
                        ZZ_2Nu2Q_2022EE,
                      ]


#################################################################### 2023 (Run3Summer23NanoAODv12) ####################################################################
TTZ_ZtoNuNu_2023         = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_ZtoNuNu_2023")
TTZ_ZtoNuNu_2023.sigma   = 0.1638 #pb FLAF crossSections13p6TeV.yaml: XSDB TTNuNu amcatnlo
TTZ_ZtoNuNu_2023.year    = 2023
TTZ_ZtoNuNu_2023.dataset = "/TTNuNu_TuneCP5_13p6TeV_amcatnlo-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v15-v3/NANOAODSIM"
TTZ_ZtoNuNu_2023.process = "TTZ_2023"
TTZ_ZtoNuNu_2023.EE      = 0

TTZ_ZtoQQ_2023         = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_ZtoQQ_2023")
TTZ_ZtoQQ_2023.sigma   = 0.6603 #pb FLAF crossSections13p6TeV.yaml: XSDB TTZ-ZtoQQ-1Jets amcatnloFXFX
TTZ_ZtoQQ_2023.year    = 2023
TTZ_ZtoQQ_2023.dataset = "/TTZ-ZtoQQ-1Jets_TuneCP5_13p6TeV_amcatnloFXFX-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v15-v3/NANOAODSIM"
TTZ_ZtoQQ_2023.process = "TTZ_2023"
TTZ_ZtoQQ_2023.EE      = 0

WW_LNu2Q_2023         = sample(ROOT.kCyan+2, 1, 1001, "WW", "WW_LNu2Q_2023")
WW_LNu2Q_2023.sigma   = 48.94 #pb FLAF crossSections13p6TeV.yaml: XSDB WWtoLNu2Q powheg
WW_LNu2Q_2023.year    = 2023
WW_LNu2Q_2023.dataset = "/WWtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v3/NANOAODSIM"
WW_LNu2Q_2023.process = "WW_2023"
WW_LNu2Q_2023.EE      = 0

WZ_LNu2Q_2023         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_LNu2Q_2023")
WZ_LNu2Q_2023.sigma   = 15.87 #pb FLAF crossSections13p6TeV.yaml: XSDB WZtoLNu2Q powheg
WZ_LNu2Q_2023.year    = 2023
WZ_LNu2Q_2023.dataset = "/WZtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v2/NANOAODSIM"
WZ_LNu2Q_2023.process = "WZ_2023"
WZ_LNu2Q_2023.EE      = 0

WZ_L3Nu_2023         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_L3Nu_2023")
WZ_L3Nu_2023.sigma   = 3.077 #pb not in FLAF: GenXSecAnalyzer on the MiniAOD (2022 and 2024, same value), see the header
WZ_L3Nu_2023.year    = 2023
WZ_L3Nu_2023.dataset = "/WZtoL3Nu_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v15-v2/NANOAODSIM"
WZ_L3Nu_2023.process = "WZ_2023"
WZ_L3Nu_2023.EE      = 0

WZ_2Nu2Q_2023         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_2Nu2Q_2023")
WZ_2Nu2Q_2023.sigma   = 6.393 #pb not in FLAF: GenXSecAnalyzer on the MiniAOD (2022 and 2024, same value), see the header
WZ_2Nu2Q_2023.year    = 2023
WZ_2Nu2Q_2023.dataset = "/WZto2Nu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v15-v2/NANOAODSIM"
WZ_2Nu2Q_2023.process = "WZ_2023"
WZ_2Nu2Q_2023.EE      = 0

ZZ_2Nu2Q_2023         = sample(ROOT.kTeal+3, 1, 1001, "ZZ", "ZZ_2Nu2Q_2023")
ZZ_2Nu2Q_2023.sigma   = 4.826 #pb FLAF crossSections13p6TeV.yaml: XSDB ZZto2Nu2Q powheg
ZZ_2Nu2Q_2023.year    = 2023
ZZ_2Nu2Q_2023.dataset = "/ZZto2Nu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v3/NANOAODSIM"
ZZ_2Nu2Q_2023.process = "ZZ_2023"
ZZ_2Nu2Q_2023.EE      = 0

TTZ_2023            = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_2023")
TTZ_2023.year       = 2023
TTZ_2023.components = [
                        TTZ_ZtoNuNu_2023,
                        TTZ_ZtoQQ_2023,
                      ]

WW_2023            = sample(ROOT.kCyan+2, 1, 1001, "WW", "WW_2023")
WW_2023.year       = 2023
WW_2023.components = [
                        WW_LNu2Q_2023,
                      ]

WZ_2023            = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_2023")
WZ_2023.year       = 2023
WZ_2023.components = [
                        WZ_LNu2Q_2023,
                        WZ_L3Nu_2023,
                        WZ_2Nu2Q_2023,
                      ]

ZZ_2023            = sample(ROOT.kTeal+3, 1, 1001, "ZZ", "ZZ_2023")
ZZ_2023.year       = 2023
ZZ_2023.components = [
                        ZZ_2Nu2Q_2023,
                      ]


#################################################################### 2023postBPix (Run3Summer23BPixNanoAODv12) ####################################################################
TTZ_ZtoNuNu_2023postBPix         = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_ZtoNuNu_2023postBPix")
TTZ_ZtoNuNu_2023postBPix.sigma   = 0.1638 #pb FLAF crossSections13p6TeV.yaml: XSDB TTNuNu amcatnlo
TTZ_ZtoNuNu_2023postBPix.year    = 2023
TTZ_ZtoNuNu_2023postBPix.dataset = "/TTNuNu_TuneCP5_13p6TeV_amcatnlo-pythia8/Run3Summer23BPixNanoAODv12-130X_mcRun3_2023_realistic_postBPix_v6-v2/NANOAODSIM"
TTZ_ZtoNuNu_2023postBPix.process = "TTZ_2023postBPix"
TTZ_ZtoNuNu_2023postBPix.EE      = 1

TTZ_ZtoQQ_2023postBPix         = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_ZtoQQ_2023postBPix")
TTZ_ZtoQQ_2023postBPix.sigma   = 0.6603 #pb FLAF crossSections13p6TeV.yaml: XSDB TTZ-ZtoQQ-1Jets amcatnloFXFX
TTZ_ZtoQQ_2023postBPix.year    = 2023
TTZ_ZtoQQ_2023postBPix.dataset = "/TTZ-ZtoQQ-1Jets_TuneCP5_13p6TeV_amcatnloFXFX-pythia8/Run3Summer23BPixNanoAODv12-130X_mcRun3_2023_realistic_postBPix_v6-v2/NANOAODSIM"
TTZ_ZtoQQ_2023postBPix.process = "TTZ_2023postBPix"
TTZ_ZtoQQ_2023postBPix.EE      = 1

WW_LNu2Q_2023postBPix         = sample(ROOT.kCyan+2, 1, 1001, "WW", "WW_LNu2Q_2023postBPix")
WW_LNu2Q_2023postBPix.sigma   = 48.94 #pb FLAF crossSections13p6TeV.yaml: XSDB WWtoLNu2Q powheg
WW_LNu2Q_2023postBPix.year    = 2023
WW_LNu2Q_2023postBPix.dataset = "/WWtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23BPixNanoAODv12-130X_mcRun3_2023_realistic_postBPix_v2-v3/NANOAODSIM"
WW_LNu2Q_2023postBPix.process = "WW_2023postBPix"
WW_LNu2Q_2023postBPix.EE      = 1

WZ_LNu2Q_2023postBPix         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_LNu2Q_2023postBPix")
WZ_LNu2Q_2023postBPix.sigma   = 15.87 #pb FLAF crossSections13p6TeV.yaml: XSDB WZtoLNu2Q powheg
WZ_LNu2Q_2023postBPix.year    = 2023
WZ_LNu2Q_2023postBPix.dataset = "/WZtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23BPixNanoAODv12-130X_mcRun3_2023_realistic_postBPix_v2-v2/NANOAODSIM"
WZ_LNu2Q_2023postBPix.process = "WZ_2023postBPix"
WZ_LNu2Q_2023postBPix.EE      = 1

WZ_L3Nu_2023postBPix         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_L3Nu_2023postBPix")
WZ_L3Nu_2023postBPix.sigma   = 3.077 #pb not in FLAF: GenXSecAnalyzer on the MiniAOD (2022 and 2024, same value), see the header
WZ_L3Nu_2023postBPix.year    = 2023
WZ_L3Nu_2023postBPix.dataset = "/WZtoL3Nu_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23BPixNanoAODv12-130X_mcRun3_2023_realistic_postBPix_v6-v2/NANOAODSIM"
WZ_L3Nu_2023postBPix.process = "WZ_2023postBPix"
WZ_L3Nu_2023postBPix.EE      = 1

WZ_2Nu2Q_2023postBPix         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_2Nu2Q_2023postBPix")
WZ_2Nu2Q_2023postBPix.sigma   = 6.393 #pb not in FLAF: GenXSecAnalyzer on the MiniAOD (2022 and 2024, same value), see the header
WZ_2Nu2Q_2023postBPix.year    = 2023
WZ_2Nu2Q_2023postBPix.dataset = "/WZto2Nu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23BPixNanoAODv12-130X_mcRun3_2023_realistic_postBPix_v6-v2/NANOAODSIM"
WZ_2Nu2Q_2023postBPix.process = "WZ_2023postBPix"
WZ_2Nu2Q_2023postBPix.EE      = 1

ZZ_2Nu2Q_2023postBPix         = sample(ROOT.kTeal+3, 1, 1001, "ZZ", "ZZ_2Nu2Q_2023postBPix")
ZZ_2Nu2Q_2023postBPix.sigma   = 4.826 #pb FLAF crossSections13p6TeV.yaml: XSDB ZZto2Nu2Q powheg
ZZ_2Nu2Q_2023postBPix.year    = 2023
ZZ_2Nu2Q_2023postBPix.dataset = "/ZZto2Nu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23BPixNanoAODv12-130X_mcRun3_2023_realistic_postBPix_v2-v3/NANOAODSIM"
ZZ_2Nu2Q_2023postBPix.process = "ZZ_2023postBPix"
ZZ_2Nu2Q_2023postBPix.EE      = 1

TTZ_2023postBPix            = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_2023postBPix")
TTZ_2023postBPix.year       = 2023
TTZ_2023postBPix.components = [
                        TTZ_ZtoNuNu_2023postBPix,
                        TTZ_ZtoQQ_2023postBPix,
                      ]

WW_2023postBPix            = sample(ROOT.kCyan+2, 1, 1001, "WW", "WW_2023postBPix")
WW_2023postBPix.year       = 2023
WW_2023postBPix.components = [
                        WW_LNu2Q_2023postBPix,
                      ]

WZ_2023postBPix            = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_2023postBPix")
WZ_2023postBPix.year       = 2023
WZ_2023postBPix.components = [
                        WZ_LNu2Q_2023postBPix,
                        WZ_L3Nu_2023postBPix,
                        WZ_2Nu2Q_2023postBPix,
                      ]

ZZ_2023postBPix            = sample(ROOT.kTeal+3, 1, 1001, "ZZ", "ZZ_2023postBPix")
ZZ_2023postBPix.year       = 2023
ZZ_2023postBPix.components = [
                        ZZ_2Nu2Q_2023postBPix,
                      ]


#################################################################### dictionary ####################################################################
samples_dict_minor_bkg_run3 = {
    ########## 2022
    "TTZ_2022":                        TTZ_2022,
    "TTZ_ZtoNuNu_2022":                TTZ_ZtoNuNu_2022,
    "TTZ_ZtoQQ_2022":                  TTZ_ZtoQQ_2022,
    "WW_2022":                         WW_2022,
    "WW_LNu2Q_2022":                   WW_LNu2Q_2022,
    "WZ_2022":                         WZ_2022,
    "WZ_LNu2Q_2022":                   WZ_LNu2Q_2022,
    "WZ_L3Nu_2022":                    WZ_L3Nu_2022,
    "WZ_2Nu2Q_2022":                   WZ_2Nu2Q_2022,
    "ZZ_2022":                         ZZ_2022,
    "ZZ_2Nu2Q_2022":                   ZZ_2Nu2Q_2022,
    ########## 2022EE
    "TTZ_2022EE":                      TTZ_2022EE,
    "TTZ_ZtoNuNu_2022EE":              TTZ_ZtoNuNu_2022EE,
    "TTZ_ZtoQQ_2022EE":                TTZ_ZtoQQ_2022EE,
    "WW_2022EE":                       WW_2022EE,
    "WW_LNu2Q_2022EE":                 WW_LNu2Q_2022EE,
    "WZ_2022EE":                       WZ_2022EE,
    "WZ_LNu2Q_2022EE":                 WZ_LNu2Q_2022EE,
    "WZ_L3Nu_2022EE":                  WZ_L3Nu_2022EE,
    "WZ_2Nu2Q_2022EE":                 WZ_2Nu2Q_2022EE,
    "ZZ_2022EE":                       ZZ_2022EE,
    "ZZ_2Nu2Q_2022EE":                 ZZ_2Nu2Q_2022EE,
    ########## 2023
    "TTZ_2023":                        TTZ_2023,
    "TTZ_ZtoNuNu_2023":                TTZ_ZtoNuNu_2023,
    "TTZ_ZtoQQ_2023":                  TTZ_ZtoQQ_2023,
    "WW_2023":                         WW_2023,
    "WW_LNu2Q_2023":                   WW_LNu2Q_2023,
    "WZ_2023":                         WZ_2023,
    "WZ_LNu2Q_2023":                   WZ_LNu2Q_2023,
    "WZ_L3Nu_2023":                    WZ_L3Nu_2023,
    "WZ_2Nu2Q_2023":                   WZ_2Nu2Q_2023,
    "ZZ_2023":                         ZZ_2023,
    "ZZ_2Nu2Q_2023":                   ZZ_2Nu2Q_2023,
    ########## 2023postBPix
    "TTZ_2023postBPix":                TTZ_2023postBPix,
    "TTZ_ZtoNuNu_2023postBPix":        TTZ_ZtoNuNu_2023postBPix,
    "TTZ_ZtoQQ_2023postBPix":          TTZ_ZtoQQ_2023postBPix,
    "WW_2023postBPix":                 WW_2023postBPix,
    "WW_LNu2Q_2023postBPix":           WW_LNu2Q_2023postBPix,
    "WZ_2023postBPix":                 WZ_2023postBPix,
    "WZ_LNu2Q_2023postBPix":           WZ_LNu2Q_2023postBPix,
    "WZ_L3Nu_2023postBPix":            WZ_L3Nu_2023postBPix,
    "WZ_2Nu2Q_2023postBPix":           WZ_2Nu2Q_2023postBPix,
    "ZZ_2023postBPix":                 ZZ_2023postBPix,
    "ZZ_2Nu2Q_2023postBPix":           ZZ_2Nu2Q_2023postBPix,
    ########## 2024: the same objects of samples_minorBkg_2024.py
    "TTZ_2024":                        samples_dict_minor_bkg_2024["TTZ_2024"],
    "TTZ_ZtoNuNu_2024":                samples_dict_minor_bkg_2024["TTZ_ZtoNuNu_2024"],
    "TTZ_ZtoQQ_2024":                  samples_dict_minor_bkg_2024["TTZ_ZtoQQ_2024"],
    "WW_2024":                         samples_dict_minor_bkg_2024["WW_2024"],
    "WW_LNu2Q_2024":                   samples_dict_minor_bkg_2024["WW_LNu2Q_2024"],
    "WZ_2024":                         samples_dict_minor_bkg_2024["WZ_2024"],
    "WZ_LNu2Q_2024":                   samples_dict_minor_bkg_2024["WZ_LNu2Q_2024"],
    "WZ_L3Nu_2024":                    samples_dict_minor_bkg_2024["WZ_L3Nu_2024"],
    "WZ_2Nu2Q_2024":                   samples_dict_minor_bkg_2024["WZ_2Nu2Q_2024"],
    "ZZ_2024":                         samples_dict_minor_bkg_2024["ZZ_2024"],
    "ZZ_2Nu2Q_2024":                   samples_dict_minor_bkg_2024["ZZ_2Nu2Q_2024"],
}
