import ROOT
import os

path = os.path.dirname(os.path.abspath(__file__))

class sample:
    def __init__(self, color, style, fill, leglabel, label):
        self.color = color
        self.style = style
        self.fill = fill
        self.leglabel = leglabel
        self.label = label

# Minor backgrounds 2024 (RunIII2024Summer24NanoAODv15): ttZ, ttW, ttH, single top t/s-channel, WW, WZ, ZZ, tWZ, tZq, tttt.
# Loaded in samples.py (sample_dict.update(samples_dict_minor_bkg_2024)), as the signals.
# One aggregate per process (<process>_2024), whose components have process = "<process>_2024" (needed by getoutputs.py).
# No unix_code (not used), as for TW_2024.
#
# Cross sections from FLAF (HH->bbtautau): config/crossSections13p6TeV.yaml, the entries used by config/Run3_2024/datasets.yaml.
# FIXME: samples not in FLAF, cross section derived from a FLAF sample of the same process and generator times a ratio of branching
#        ratios, or taken from McM (generator setting): to be checked against XSDB. sigma only enters the normalization of the
#        histograms (postSelector), not the skimming nor the selection efficiencies.

# same values as in samples.py
BR_t_to_bqq_13p6TeV     = 0.665                         # https://pdg.lbl.gov/2026/listings/rpp2026-list-t-quark.pdf
BR_t_to_blv_13p6TeV     = 0.1110 + 0.1140 + 0.107       # (e+mu+tau) https://pdg.lbl.gov/2026/listings/rpp2026-list-t-quark.pdf
BR_W_to_qq_13p6TeV      = 0.6741                        # https://pdg.lbl.gov/2026/listings/rpp2026-list-w-boson.pdf
BR_W_to_lv_13p6TeV      = 0.1071 + 0.1063 + 0.1138      # (e+mu+tau) https://pdg.lbl.gov/2026/listings/rpp2026-list-w-boson.pdf
# Z and H branching ratios, ttH and s-channel single top cross sections
BR_Z_to_vv_13p6TeV      = 0.2000                        # (invisible) https://pdg.lbl.gov/2026/listings/rpp2026-list-z-boson.pdf
BR_Z_to_qq_13p6TeV      = 0.69911                       # (hadrons) https://pdg.lbl.gov/2026/listings/rpp2026-list-z-boson.pdf
BR_Z_to_ll_13p6TeV      = 0.033632 + 0.033662 + 0.033696 # (e+mu+tau) https://pdg.lbl.gov/2026/listings/rpp2026-list-z-boson.pdf
BR_H_to_bb_M125         = 0.5824                        # as in FLAF crossSections13p6TeV.yaml (TTHto2B_M125)
sigma_ttH_13p6TeV       = 0.57                          # https://twiki.cern.ch/twiki/bin/view/LHCPhysics/LHCHWG136TeVxsec_extrap (as in FLAF)
sigma_s_t_13p6TeV       = 7.244                         # s-channel top,     https://twiki.cern.ch/twiki/bin/view/LHCPhysics/SingleTopNNLORef (as in FLAF)
sigma_s_tbar_13p6TeV    = 4.534                         # s-channel antitop, https://twiki.cern.ch/twiki/bin/view/LHCPhysics/SingleTopNNLORef (as in FLAF)


################################ ttZ ################################
TTZ_ZtoNuNu_2024         = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_ZtoNuNu_2024")
TTZ_ZtoNuNu_2024.sigma   = 0.1638 #pb FLAF crossSections13p6TeV.yaml: XSDB TTNuNu amcatnlo
TTZ_ZtoNuNu_2024.year    = 2024
TTZ_ZtoNuNu_2024.dataset = "/TTNuNu_TuneCP5_13p6TeV_amcatnlo-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
TTZ_ZtoNuNu_2024.process = "TTZ_2024"
TTZ_ZtoNuNu_2024.EE      = 0

TTZ_ZtoQQ_2024         = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_ZtoQQ_2024")
TTZ_ZtoQQ_2024.sigma   = 0.6603 #pb FLAF crossSections13p6TeV.yaml: XSDB TTZ-ZtoQQ-1Jets amcatnloFXFX
TTZ_ZtoQQ_2024.year    = 2024
TTZ_ZtoQQ_2024.dataset = "/TTZ-ZtoQQ-1Jets_TuneCP5_13p6TeV_amcatnloFXFXold-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
TTZ_ZtoQQ_2024.process = "TTZ_2024"
TTZ_ZtoQQ_2024.EE      = 0

TTZ_ZtoLL_MLL50_2024         = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_ZtoLL_MLL50_2024")
TTZ_ZtoLL_MLL50_2024.sigma   = 0.08646 #pb FLAF crossSections13p6TeV.yaml: XSDB TTLL_MLL-50 amcatnlo
TTZ_ZtoLL_MLL50_2024.year    = 2024
TTZ_ZtoLL_MLL50_2024.dataset = "/TTLL_Bin-MLL-50_TuneCP5_13p6TeV_amcatnlo-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
TTZ_ZtoLL_MLL50_2024.process = "TTZ_2024"
TTZ_ZtoLL_MLL50_2024.EE      = 0

TTZ_ZtoLL_MLL4to50_2024         = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_ZtoLL_MLL4to50_2024")
TTZ_ZtoLL_MLL4to50_2024.sigma   = 0.03949 #pb FLAF crossSections13p6TeV.yaml: XSDB TTLL_MLL-4to50 amcatnlo
TTZ_ZtoLL_MLL4to50_2024.year    = 2024
TTZ_ZtoLL_MLL4to50_2024.dataset = "/TTLL_Bin-MLL-4to50_TuneCP5_13p6TeV_amcatnlo-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
TTZ_ZtoLL_MLL4to50_2024.process = "TTZ_2024"
TTZ_ZtoLL_MLL4to50_2024.EE      = 0

TTZ_2024            = sample(ROOT.kOrange+7, 1, 1001, "t#bar{t}Z", "TTZ_2024")
TTZ_2024.year       = 2024
TTZ_2024.components = [
                        TTZ_ZtoNuNu_2024,
                        TTZ_ZtoQQ_2024,
                        TTZ_ZtoLL_MLL50_2024,
                        TTZ_ZtoLL_MLL4to50_2024
                      ]

################################ ttW ################################
TTW_WtoLNu_2024         = sample(ROOT.kOrange+4, 1, 1001, "t#bar{t}W", "TTW_WtoLNu_2024")
TTW_WtoLNu_2024.sigma   = 0.2505 #pb FLAF crossSections13p6TeV.yaml: XSDB TTLNu-1Jets amcatnloFXFX
TTW_WtoLNu_2024.year    = 2024
TTW_WtoLNu_2024.dataset = "/TTLNu-1Jets_TuneCP5_13p6TeV_amcatnloFXFX-pythia8/RunIII2024Summer24NanoAODv15-mg35x_150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
TTW_WtoLNu_2024.process = "TTW_2024"
TTW_WtoLNu_2024.EE      = 0

TTW_WtoQQ_2024         = sample(ROOT.kOrange+4, 1, 1001, "t#bar{t}W", "TTW_WtoQQ_2024")
TTW_WtoQQ_2024.sigma   = 0.2505 * BR_W_to_qq_13p6TeV / BR_W_to_lv_13p6TeV #pb FIXME not in FLAF: TTLNu-1Jets (FLAF) * BR(W->qq)/BR(W->lv), to be checked in XSDB
TTW_WtoQQ_2024.year    = 2024
TTW_WtoQQ_2024.dataset = "/TTW-WtoQQ-1Jets_TuneCP5_13p6TeV_amcatnloFXFXold-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
TTW_WtoQQ_2024.process = "TTW_2024"
TTW_WtoQQ_2024.EE      = 0

TTW_2024            = sample(ROOT.kOrange+4, 1, 1001, "t#bar{t}W", "TTW_2024")
TTW_2024.year       = 2024
TTW_2024.components = [
                        TTW_WtoLNu_2024,
                        TTW_WtoQQ_2024
                      ]

################################ ttH ################################
TTH_Hto2B_2024         = sample(ROOT.kOrange-3, 1, 1001, "t#bar{t}H", "TTH_Hto2B_2024")
TTH_Hto2B_2024.sigma   = sigma_ttH_13p6TeV * BR_H_to_bb_M125 #pb FLAF crossSections13p6TeV.yaml
TTH_Hto2B_2024.year    = 2024
TTH_Hto2B_2024.dataset = "/TTH-Hto2B_Par-M-125_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
TTH_Hto2B_2024.process = "TTH_2024"
TTH_Hto2B_2024.EE      = 0

TTH_HtoNon2B_2024         = sample(ROOT.kOrange-3, 1, 1001, "t#bar{t}H", "TTH_HtoNon2B_2024")
TTH_HtoNon2B_2024.sigma   = sigma_ttH_13p6TeV * (1 - BR_H_to_bb_M125) #pb FLAF crossSections13p6TeV.yaml
TTH_HtoNon2B_2024.year    = 2024
TTH_HtoNon2B_2024.dataset = "/TTH-HtoNon2B_Par-M-125_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
TTH_HtoNon2B_2024.process = "TTH_2024"
TTH_HtoNon2B_2024.EE      = 0

TTH_2024            = sample(ROOT.kOrange-3, 1, 1001, "t#bar{t}H", "TTH_2024")
TTH_2024.year       = 2024
TTH_2024.components = [
                        TTH_Hto2B_2024,
                        TTH_HtoNon2B_2024
                      ]

################################ single top t-channel ################################
# XSDB values (4FS powheg) as used by FLAF: ~20% lower than NNLO (5FS) * BR, sigma_t = 145.0 pb, sigma_tbar = 87.2 pb
# (https://twiki.cern.ch/twiki/bin/view/LHCPhysics/SingleTopNNLORef), the normalization used for TT and TW in samples.py
ST_tchannel_TBbarQtoLNu_2024        = sample(ROOT.kViolet-9, 1, 1001, "single t (t-ch.)", "ST_tchannel_TBbarQtoLNu_2024")
ST_tchannel_TBbarQtoLNu_2024.sigma   = 38.6 #pb FLAF crossSections13p6TeV.yaml: XSDB (NNLO*BR: 145.0 * BR_t_to_blv_13p6TeV)
ST_tchannel_TBbarQtoLNu_2024.year    = 2024
ST_tchannel_TBbarQtoLNu_2024.dataset = "/TBbarQtoLNu-t-channel-4FS_TuneCP5_13p6TeV_powheg-madspin-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v8/NANOAODSIM"
ST_tchannel_TBbarQtoLNu_2024.process = "ST_tchannel_2024"
ST_tchannel_TBbarQtoLNu_2024.EE      = 0

ST_tchannel_TbarBQtoLNu_2024         = sample(ROOT.kViolet-9, 1, 1001, "single t (t-ch.)", "ST_tchannel_TbarBQtoLNu_2024")
ST_tchannel_TbarBQtoLNu_2024.sigma   = 23.34 #pb FLAF crossSections13p6TeV.yaml: XSDB (NNLO*BR: 87.2 * BR_t_to_blv_13p6TeV)
ST_tchannel_TbarBQtoLNu_2024.year    = 2024
ST_tchannel_TbarBQtoLNu_2024.dataset = "/TbarBQtoLNu-t-channel-4FS_TuneCP5_13p6TeV_powheg-madspin-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v8/NANOAODSIM"
ST_tchannel_TbarBQtoLNu_2024.process = "ST_tchannel_2024"
ST_tchannel_TbarBQtoLNu_2024.EE      = 0

ST_tchannel_TBbarQto2Q_2024         = sample(ROOT.kViolet-9, 1, 1001, "single t (t-ch.)", "ST_tchannel_TBbarQto2Q_2024")
ST_tchannel_TBbarQto2Q_2024.sigma   = 77.26 #pb FLAF crossSections13p6TeV.yaml: XSDB (NNLO*BR: 145.0 * BR_t_to_bqq_13p6TeV)
ST_tchannel_TBbarQto2Q_2024.year    = 2024
ST_tchannel_TBbarQto2Q_2024.dataset = "/TBbarQto2Q-t-channel-4FS_TuneCP5_13p6TeV_powheg-madspin-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
ST_tchannel_TBbarQto2Q_2024.process = "ST_tchannel_2024"
ST_tchannel_TBbarQto2Q_2024.EE      = 0

ST_tchannel_TbarBQto2Q_2024         = sample(ROOT.kViolet-9, 1, 1001, "single t (t-ch.)", "ST_tchannel_TbarBQto2Q_2024")
ST_tchannel_TbarBQto2Q_2024.sigma   = 46.73 #pb FLAF crossSections13p6TeV.yaml: XSDB (NNLO*BR: 87.2 * BR_t_to_bqq_13p6TeV)
ST_tchannel_TbarBQto2Q_2024.year    = 2024
ST_tchannel_TbarBQto2Q_2024.dataset = "/TbarBQto2Q-t-channel-4FS_TuneCP5_13p6TeV_powheg-madspin-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
ST_tchannel_TbarBQto2Q_2024.process = "ST_tchannel_2024"
ST_tchannel_TbarBQto2Q_2024.EE      = 0

ST_tchannel_2024            = sample(ROOT.kViolet-9, 1, 1001, "single t (t-ch.)", "ST_tchannel_2024")
ST_tchannel_2024.year       = 2024
ST_tchannel_2024.components = [
                                ST_tchannel_TBbarQtoLNu_2024,
                                ST_tchannel_TbarBQtoLNu_2024,
                                ST_tchannel_TBbarQto2Q_2024,
                                ST_tchannel_TbarBQto2Q_2024
                              ]

################################ single top s-channel ################################
ST_schannel_TBbartoLNu_2024         = sample(ROOT.kViolet+6, 1, 1001, "single t (s-ch.)", "ST_schannel_TBbartoLNu_2024")
ST_schannel_TBbartoLNu_2024.sigma   = sigma_s_t_13p6TeV * BR_t_to_blv_13p6TeV #pb sigma_s from FLAF crossSections13p6TeV.yaml
ST_schannel_TBbartoLNu_2024.year    = 2024
ST_schannel_TBbartoLNu_2024.dataset = "/TBbartoLNu-s-channel_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
ST_schannel_TBbartoLNu_2024.process = "ST_schannel_2024"
ST_schannel_TBbartoLNu_2024.EE      = 0

ST_schannel_TbarBtoLNu_2024         = sample(ROOT.kViolet+6, 1, 1001, "single t (s-ch.)", "ST_schannel_TbarBtoLNu_2024")
ST_schannel_TbarBtoLNu_2024.sigma   = sigma_s_tbar_13p6TeV * BR_t_to_blv_13p6TeV #pb sigma_s from FLAF crossSections13p6TeV.yaml
ST_schannel_TbarBtoLNu_2024.year    = 2024
ST_schannel_TbarBtoLNu_2024.dataset = "/TbarBtoLNu-s-channel_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
ST_schannel_TbarBtoLNu_2024.process = "ST_schannel_2024"
ST_schannel_TbarBtoLNu_2024.EE      = 0

ST_schannel_TBbarto2Q_2024         = sample(ROOT.kViolet+6, 1, 1001, "single t (s-ch.)", "ST_schannel_TBbarto2Q_2024")
ST_schannel_TBbarto2Q_2024.sigma   = sigma_s_t_13p6TeV * BR_t_to_bqq_13p6TeV #pb sigma_s from FLAF crossSections13p6TeV.yaml
ST_schannel_TBbarto2Q_2024.year    = 2024
ST_schannel_TBbarto2Q_2024.dataset = "/TBbarto2Q-s-channel_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
ST_schannel_TBbarto2Q_2024.process = "ST_schannel_2024"
ST_schannel_TBbarto2Q_2024.EE      = 0

ST_schannel_TbarBto2Q_2024         = sample(ROOT.kViolet+6, 1, 1001, "single t (s-ch.)", "ST_schannel_TbarBto2Q_2024")
ST_schannel_TbarBto2Q_2024.sigma   = sigma_s_tbar_13p6TeV * BR_t_to_bqq_13p6TeV #pb sigma_s from FLAF crossSections13p6TeV.yaml
ST_schannel_TbarBto2Q_2024.year    = 2024
ST_schannel_TbarBto2Q_2024.dataset = "/TbarBto2Q-s-channel_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
ST_schannel_TbarBto2Q_2024.process = "ST_schannel_2024"
ST_schannel_TbarBto2Q_2024.EE      = 0

ST_schannel_2024            = sample(ROOT.kViolet+6, 1, 1001, "single t (s-ch.)", "ST_schannel_2024")
ST_schannel_2024.year       = 2024
ST_schannel_2024.components = [
                                ST_schannel_TBbartoLNu_2024,
                                ST_schannel_TbarBtoLNu_2024,
                                ST_schannel_TBbarto2Q_2024,
                                ST_schannel_TbarBto2Q_2024
                              ]

################################ WW ################################
WW_2L2Nu_2024         = sample(ROOT.kCyan+2, 1, 1001, "WW", "WW_2L2Nu_2024")
WW_2L2Nu_2024.sigma   = 11.79 #pb FLAF crossSections13p6TeV.yaml: XSDB WWto2L2Nu powheg
WW_2L2Nu_2024.year    = 2024
WW_2L2Nu_2024.dataset = "/WWto2L2Nu_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
WW_2L2Nu_2024.process = "WW_2024"
WW_2L2Nu_2024.EE      = 0

WW_LNu2Q_2024         = sample(ROOT.kCyan+2, 1, 1001, "WW", "WW_LNu2Q_2024")
WW_LNu2Q_2024.sigma   = 48.94 #pb FLAF crossSections13p6TeV.yaml: XSDB WWtoLNu2Q powheg
WW_LNu2Q_2024.year    = 2024
WW_LNu2Q_2024.dataset = "/WWtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
WW_LNu2Q_2024.process = "WW_2024"
WW_LNu2Q_2024.EE      = 0

WW_4Q_2024         = sample(ROOT.kCyan+2, 1, 1001, "WW", "WW_4Q_2024")
WW_4Q_2024.sigma   = 50.79 #pb FLAF crossSections13p6TeV.yaml: XSDB WWto4Q powheg
WW_4Q_2024.year    = 2024
WW_4Q_2024.dataset = "/WWto4Q_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
WW_4Q_2024.process = "WW_2024"
WW_4Q_2024.EE      = 0

WW_2024            = sample(ROOT.kCyan+2, 1, 1001, "WW", "WW_2024")
WW_2024.year       = 2024
WW_2024.components = [
                       WW_2L2Nu_2024,
                       WW_LNu2Q_2024,
                       WW_4Q_2024
                     ]

################################ WZ ################################
WZ_3LNu_2024         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_3LNu_2024")
WZ_3LNu_2024.sigma   = 4.924 #pb FLAF crossSections13p6TeV.yaml: XSDB WZto3LNu powheg
WZ_3LNu_2024.year    = 2024
WZ_3LNu_2024.dataset = "/WZto3LNu_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
WZ_3LNu_2024.process = "WZ_2024"
WZ_3LNu_2024.EE      = 0

WZ_LNu2Q_2024         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_LNu2Q_2024")
WZ_LNu2Q_2024.sigma   = 15.87 #pb FLAF crossSections13p6TeV.yaml: XSDB WZtoLNu2Q powheg
WZ_LNu2Q_2024.year    = 2024
WZ_LNu2Q_2024.dataset = "/WZtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
WZ_LNu2Q_2024.process = "WZ_2024"
WZ_LNu2Q_2024.EE      = 0

WZ_2L2Q_2024         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_2L2Q_2024")
WZ_2L2Q_2024.sigma   = 7.568 #pb FLAF crossSections13p6TeV.yaml: XSDB WZto2L2Q powheg
WZ_2L2Q_2024.year    = 2024
WZ_2L2Q_2024.dataset = "/WZto2L2Q_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
WZ_2L2Q_2024.process = "WZ_2024"
WZ_2L2Q_2024.EE      = 0

WZ_L3Nu_2024         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_L3Nu_2024")
WZ_L3Nu_2024.sigma   = 15.87 * BR_Z_to_vv_13p6TeV / BR_Z_to_qq_13p6TeV #pb FIXME not in FLAF datasets (its WZtoL3Nu_powheg entry copies WZto3LNu): WZtoLNu2Q powheg (FLAF) * BR(Z->vv)/BR(Z->qq), to be checked in XSDB
WZ_L3Nu_2024.year    = 2024
WZ_L3Nu_2024.dataset = "/WZtoL3Nu_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
WZ_L3Nu_2024.process = "WZ_2024"
WZ_L3Nu_2024.EE      = 0

WZ_2Nu2Q_2024         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_2Nu2Q_2024")
WZ_2Nu2Q_2024.sigma   = 15.87 * (BR_W_to_qq_13p6TeV * BR_Z_to_vv_13p6TeV) / (BR_W_to_lv_13p6TeV * BR_Z_to_qq_13p6TeV) #pb FIXME not in FLAF: WZtoLNu2Q powheg (FLAF) * BR(W->qq)BR(Z->vv)/(BR(W->lv)BR(Z->qq)), to be checked in XSDB
WZ_2Nu2Q_2024.year    = 2024
WZ_2Nu2Q_2024.dataset = "/WZto2Nu2Q_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
WZ_2Nu2Q_2024.process = "WZ_2024"
WZ_2Nu2Q_2024.EE      = 0

WZ_4Q_2024         = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_4Q_2024")
WZ_4Q_2024.sigma   = 12.11 * BR_W_to_qq_13p6TeV / BR_W_to_lv_13p6TeV #pb FIXME not in FLAF: WZtoLNu2Q-1Jets amcatnloFXFX (FLAF, 12.11) * BR(W->qq)/BR(W->lv), to be checked in XSDB
WZ_4Q_2024.year    = 2024
WZ_4Q_2024.dataset = "/WZto4Q-1Jets-4FS_TuneCP5_13p6TeV_amcatnloFXFX-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
WZ_4Q_2024.process = "WZ_2024"
WZ_4Q_2024.EE      = 0

WZ_2024            = sample(ROOT.kCyan-3, 1, 1001, "WZ", "WZ_2024")
WZ_2024.year       = 2024
WZ_2024.components = [
                       WZ_3LNu_2024,
                       WZ_LNu2Q_2024,
                       WZ_2L2Q_2024,
                       WZ_L3Nu_2024,
                       WZ_2Nu2Q_2024,
                       WZ_4Q_2024
                     ]

################################ ZZ ################################
ZZ_4L_2024         = sample(ROOT.kTeal+3, 1, 1001, "ZZ", "ZZ_4L_2024")
ZZ_4L_2024.sigma   = 1.39 #pb FLAF crossSections13p6TeV.yaml: XSDB ZZto4L powheg
ZZ_4L_2024.year    = 2024
ZZ_4L_2024.dataset = "/ZZto4L_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
ZZ_4L_2024.process = "ZZ_2024"
ZZ_4L_2024.EE      = 0

ZZ_2L2Nu_2024         = sample(ROOT.kTeal+3, 1, 1001, "ZZ", "ZZ_2L2Nu_2024")
ZZ_2L2Nu_2024.sigma   = 1.031 #pb FLAF crossSections13p6TeV.yaml: XSDB ZZto2L2Nu powheg
ZZ_2L2Nu_2024.year    = 2024
ZZ_2L2Nu_2024.dataset = "/ZZto2L2Nu_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
ZZ_2L2Nu_2024.process = "ZZ_2024"
ZZ_2L2Nu_2024.EE      = 0

ZZ_2L2Q_2024         = sample(ROOT.kTeal+3, 1, 1001, "ZZ", "ZZ_2L2Q_2024")
ZZ_2L2Q_2024.sigma   = 6.788 #pb FLAF crossSections13p6TeV.yaml: XSDB ZZto2L2Q powheg
ZZ_2L2Q_2024.year    = 2024
ZZ_2L2Q_2024.dataset = "/ZZto2L2Q_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
ZZ_2L2Q_2024.process = "ZZ_2024"
ZZ_2L2Q_2024.EE      = 0

ZZ_2Nu2Q_2024         = sample(ROOT.kTeal+3, 1, 1001, "ZZ", "ZZ_2Nu2Q_2024")
ZZ_2Nu2Q_2024.sigma   = 4.826 #pb FLAF crossSections13p6TeV.yaml: XSDB ZZto2Nu2Q powheg
ZZ_2Nu2Q_2024.year    = 2024
ZZ_2Nu2Q_2024.dataset = "/ZZto2Nu2Q_TuneCP5_13p6TeV_powheg-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
ZZ_2Nu2Q_2024.process = "ZZ_2024"
ZZ_2Nu2Q_2024.EE      = 0

ZZ_4Q_2024         = sample(ROOT.kTeal+3, 1, 1001, "ZZ", "ZZ_4Q_2024")
ZZ_4Q_2024.sigma   = 3.86 * BR_Z_to_qq_13p6TeV / (2 * BR_Z_to_ll_13p6TeV) #pb FIXME not in FLAF: ZZto2L2Q-1Jets amcatnloFXFX (FLAF, 3.86) * BR(Z->qq)/(2 BR(Z->ll)), to be checked in XSDB
ZZ_4Q_2024.year    = 2024
ZZ_4Q_2024.dataset = "/ZZto4Q-1Jets_TuneCP5_13p6TeV_amcatnloFXFX-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
ZZ_4Q_2024.process = "ZZ_2024"
ZZ_4Q_2024.EE      = 0

ZZ_2024            = sample(ROOT.kTeal+3, 1, 1001, "ZZ", "ZZ_2024")
ZZ_2024.year       = 2024
ZZ_2024.components = [
                       ZZ_4L_2024,
                       ZZ_2L2Nu_2024,
                       ZZ_2L2Q_2024,
                       ZZ_2Nu2Q_2024,
                       ZZ_4Q_2024
                     ]

################################ tWZ ################################
tWZ_Tto2Q_WtoLNu_Zto2L_2024         = sample(ROOT.kPink-4, 1, 1001, "tWZ", "tWZ_Tto2Q_WtoLNu_Zto2L_2024")
tWZ_Tto2Q_WtoLNu_Zto2L_2024.sigma   = 0.00167 #pb FIXME not in FLAF: McM generator cross section (same value for the 3 decay channels), to be checked in XSDB
tWZ_Tto2Q_WtoLNu_Zto2L_2024.year    = 2024
tWZ_Tto2Q_WtoLNu_Zto2L_2024.dataset = "/TWZ-Tto2Q-WtoLNu-Zto2L-DR1_TuneCP5_13p6TeV_amcatnlo-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
tWZ_Tto2Q_WtoLNu_Zto2L_2024.process = "tWZ_2024"
tWZ_Tto2Q_WtoLNu_Zto2L_2024.EE      = 0

tWZ_TtoLNu_Wto2Q_Zto2L_2024         = sample(ROOT.kPink-4, 1, 1001, "tWZ", "tWZ_TtoLNu_Wto2Q_Zto2L_2024")
tWZ_TtoLNu_Wto2Q_Zto2L_2024.sigma   = 0.00167 #pb FIXME not in FLAF: McM generator cross section (same value for the 3 decay channels), to be checked in XSDB
tWZ_TtoLNu_Wto2Q_Zto2L_2024.year    = 2024
tWZ_TtoLNu_Wto2Q_Zto2L_2024.dataset = "/TWZ-TtoLNu-Wto2Q-Zto2L-DR1_TuneCP5_13p6TeV_amcatnlo-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
tWZ_TtoLNu_Wto2Q_Zto2L_2024.process = "tWZ_2024"
tWZ_TtoLNu_Wto2Q_Zto2L_2024.EE      = 0

tWZ_TtoLNu_WtoLNu_Zto2L_2024         = sample(ROOT.kPink-4, 1, 1001, "tWZ", "tWZ_TtoLNu_WtoLNu_Zto2L_2024")
tWZ_TtoLNu_WtoLNu_Zto2L_2024.sigma   = 0.00167 #pb FIXME not in FLAF: McM generator cross section (same value for the 3 decay channels), to be checked in XSDB
tWZ_TtoLNu_WtoLNu_Zto2L_2024.year    = 2024
tWZ_TtoLNu_WtoLNu_Zto2L_2024.dataset = "/TWZ-TtoLNu-WtoLNu-Zto2L-DR1_TuneCP5_13p6TeV_amcatnlo-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
tWZ_TtoLNu_WtoLNu_Zto2L_2024.process = "tWZ_2024"
tWZ_TtoLNu_WtoLNu_Zto2L_2024.EE      = 0

tWZ_2024            = sample(ROOT.kPink-4, 1, 1001, "tWZ", "tWZ_2024")
tWZ_2024.year       = 2024
tWZ_2024.components = [
                        tWZ_Tto2Q_WtoLNu_Zto2L_2024,
                        tWZ_TtoLNu_Wto2Q_Zto2L_2024,
                        tWZ_TtoLNu_WtoLNu_Zto2L_2024
                      ]

################################ tZq ################################
tZq_2024         = sample(ROOT.kPink+6, 1, 1001, "tZq", "tZq_2024")
tZq_2024.sigma   = 0.08 #pb FIXME not in FLAF: McM generator cross section (Z->ll, MLL>30), to be checked in XSDB
tZq_2024.year    = 2024
tZq_2024.dataset = "/TZQB-Zto2L-4FS_Bin-MLL-30_TuneCP5_13p6TeV_amcatnlo-pythia8/RunIII2024Summer24NanoAODv15-Madgraph_2_6_5_150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
tZq_2024.process = "tZq_2024"
tZq_2024.EE      = 0

################################ tttt ################################
TTTT_2024         = sample(ROOT.kRed+3, 1, 1001, "t#bar{t}t#bar{t}", "TTTT_2024")
TTTT_2024.sigma   = 0.008213 #pb FIXME not in FLAF: McM generator cross section (= 13 TeV XSDB value), to be checked in XSDB
TTTT_2024.year    = 2024
TTTT_2024.dataset = "/TTTT_TuneCP5_13p6TeV_amcatnlo-pythia8/RunIII2024Summer24NanoAODv15-150X_mcRun3_2024_realistic_v2-v2/NANOAODSIM"
TTTT_2024.process = "TTTT_2024"
TTTT_2024.EE      = 0

samples_dict_minor_bkg_2024 = {
    ########## ttZ
    "TTZ_2024":                           TTZ_2024,
    "TTZ_ZtoNuNu_2024":                   TTZ_ZtoNuNu_2024,
    "TTZ_ZtoQQ_2024":                     TTZ_ZtoQQ_2024,
    "TTZ_ZtoLL_MLL50_2024":               TTZ_ZtoLL_MLL50_2024,
    "TTZ_ZtoLL_MLL4to50_2024":            TTZ_ZtoLL_MLL4to50_2024,
    ########## ttW
    "TTW_2024":                           TTW_2024,
    "TTW_WtoLNu_2024":                    TTW_WtoLNu_2024,
    "TTW_WtoQQ_2024":                     TTW_WtoQQ_2024,
    ########## ttH
    "TTH_2024":                           TTH_2024,
    "TTH_Hto2B_2024":                     TTH_Hto2B_2024,
    "TTH_HtoNon2B_2024":                  TTH_HtoNon2B_2024,
    ########## single top t-channel
    "ST_tchannel_2024":                   ST_tchannel_2024,
    "ST_tchannel_TBbarQtoLNu_2024":       ST_tchannel_TBbarQtoLNu_2024,
    "ST_tchannel_TbarBQtoLNu_2024":       ST_tchannel_TbarBQtoLNu_2024,
    "ST_tchannel_TBbarQto2Q_2024":        ST_tchannel_TBbarQto2Q_2024,
    "ST_tchannel_TbarBQto2Q_2024":        ST_tchannel_TbarBQto2Q_2024,
    ########## single top s-channel
    "ST_schannel_2024":                   ST_schannel_2024,
    "ST_schannel_TBbartoLNu_2024":        ST_schannel_TBbartoLNu_2024,
    "ST_schannel_TbarBtoLNu_2024":        ST_schannel_TbarBtoLNu_2024,
    "ST_schannel_TBbarto2Q_2024":         ST_schannel_TBbarto2Q_2024,
    "ST_schannel_TbarBto2Q_2024":         ST_schannel_TbarBto2Q_2024,
    ########## WW
    "WW_2024":                            WW_2024,
    "WW_2L2Nu_2024":                      WW_2L2Nu_2024,
    "WW_LNu2Q_2024":                      WW_LNu2Q_2024,
    "WW_4Q_2024":                         WW_4Q_2024,
    ########## WZ
    "WZ_2024":                            WZ_2024,
    "WZ_3LNu_2024":                       WZ_3LNu_2024,
    "WZ_LNu2Q_2024":                      WZ_LNu2Q_2024,
    "WZ_2L2Q_2024":                       WZ_2L2Q_2024,
    "WZ_L3Nu_2024":                       WZ_L3Nu_2024,
    "WZ_2Nu2Q_2024":                      WZ_2Nu2Q_2024,
    "WZ_4Q_2024":                         WZ_4Q_2024,
    ########## ZZ
    "ZZ_2024":                            ZZ_2024,
    "ZZ_4L_2024":                         ZZ_4L_2024,
    "ZZ_2L2Nu_2024":                      ZZ_2L2Nu_2024,
    "ZZ_2L2Q_2024":                       ZZ_2L2Q_2024,
    "ZZ_2Nu2Q_2024":                      ZZ_2Nu2Q_2024,
    "ZZ_4Q_2024":                         ZZ_4Q_2024,
    ########## tWZ
    "tWZ_2024":                           tWZ_2024,
    "tWZ_Tto2Q_WtoLNu_Zto2L_2024":        tWZ_Tto2Q_WtoLNu_Zto2L_2024,
    "tWZ_TtoLNu_Wto2Q_Zto2L_2024":        tWZ_TtoLNu_Wto2Q_Zto2L_2024,
    "tWZ_TtoLNu_WtoLNu_Zto2L_2024":       tWZ_TtoLNu_WtoLNu_Zto2L_2024,
    ########## tZq
    "tZq_2024":                           tZq_2024,
    ########## tttt
    "TTTT_2024":                          TTTT_2024,
}
