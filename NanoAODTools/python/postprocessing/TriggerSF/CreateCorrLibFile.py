import json
import correctionlib.schemav2 as cs

# Systematic variation of the trigger SF: SF_up/SF_down = SF +/- Delta, with Delta = |1 - SF|
# (the absolute value matters only for the few bins with SF > 1, e.g. 400-500 GeV in 2023, 2023postBPix and 2024)
def SF_up(SF_values):
    return [sf + abs(1 - sf) for sf in SF_values]

def SF_down(SF_values):
    return [sf - abs(1 - sf) for sf in SF_values]

def CreateCorrectionLibfile(triggerSF):

    corr = cs.Correction(
        name="triggerSF",
        version=1,
        inputs=[
            cs.Variable(name="PuppiMET_pt", type="real", description="Puppi MET pt"),
            cs.Variable(name="era", type="string", description="data taking era: 2022, 2022EE, 2023, 2023postBPix, 2024"),
            cs.Variable(name="type", type="string", description="insert: sf, stat_err, up (sf + |1-sf|), down (sf - |1-sf|)")
        ],
        output=cs.Variable(
            name="triggerSF", type="real", description="trigger scale factor"
        ),
        data=cs.Category(
            nodetype="category",
            input="era",
            content=[
                {
                    "key": key,
                    "value": cs.Category(
                        nodetype="category",
                        input="type",
                        content=[
                            {
                                "key": "sf",
                                "value": cs.Binning(
                                    nodetype="binning",
                                    input="PuppiMET_pt",
                                    edges=[100, 125, 150, 175, 200, 225, 250, 275, 300, 350, 400, 500, 1000],
                                    content=triggerSF[key]["SF_values"],
                                    flow="clamp"
                                )
                            },
                            {
                                "key": "stat_err",
                                "value": cs.Binning(
                                    nodetype="binning",
                                    input="PuppiMET_pt",
                                    edges=[100, 125, 150, 175, 200, 225, 250, 275, 300, 350, 400, 500, 1000],
                                    content=triggerSF[key]["SF_errors"],
                                    flow="clamp"
                                )
                            },
                            {
                                "key": "up",
                                "value": cs.Binning(
                                    nodetype="binning",
                                    input="PuppiMET_pt",
                                    edges=[100, 125, 150, 175, 200, 225, 250, 275, 300, 350, 400, 500, 1000],
                                    content=SF_up(triggerSF[key]["SF_values"]),
                                    flow="clamp"
                                )
                            },
                            {
                                "key": "down",
                                "value": cs.Binning(
                                    nodetype="binning",
                                    input="PuppiMET_pt",
                                    edges=[100, 125, 150, 175, 200, 225, 250, 275, 300, 350, 400, 500, 1000],
                                    content=SF_down(triggerSF[key]["SF_values"]),
                                    flow="clamp"
                                )
                            }
                        ]
                    )
                } for key in triggerSF.keys()
            ]
        )
    )
            
    cset = cs.CorrectionSet(schema_version=2, corrections=[corr])
    with open(f"TriggerSF.json", "w") as f:
        json.dump(cset.dict(), f, indent=2)
    return 0


# inputs
SFtrigger = {
    "2022": {    # Dec 9 2026: re-derived on the new step-1 production (fscrivan 20261113, PR #61)
        "SF_values": [0.75416, 0.65486, 0.64061, 0.72750, 0.82215, 0.89089, 0.94873, 0.97493, 0.98150, 1.00510, 0.99465, 0.99199],
        "SF_errors": [0.01938, 0.01332, 0.00983, 0.00873, 0.00783, 0.00703, 0.00596, 0.00521, 0.00368, 0.00510, 0.00295, 0.00415]
    },
    "2022EE": {    # Dec 9 2026: re-derived on the new step-1 production (fscrivan 20261117, PR #61)
        "SF_values": [1.09772, 0.99651, 0.95838, 0.96146, 0.96901, 0.97657, 0.98861, 0.98987, 0.99522, 0.99560, 0.99789, 0.99029],
        "SF_errors": [0.01431, 0.00955, 0.00677, 0.00530, 0.00426, 0.00350, 0.00303, 0.00268, 0.00182, 0.00182, 0.00149, 0.00305]
    },
    "2023": {    # Dec 4 2026: re-derived on the new step-1 production (cdiblasi 20261116, PR #57)
        "SF_values": [0.95616, 0.98148, 0.91241, 0.91936, 0.93375, 0.95013, 0.97857, 0.98873, 0.99242, 0.99817, 1.00129, 0.99832],
        "SF_errors": [0.01502, 0.01166, 0.00802, 0.00625, 0.00517, 0.00425, 0.00373, 0.00332, 0.00217, 0.00210, 0.00187, 0.00282]
    },
    "2023postBPix": {    # Dec 4 2026: re-derived on the new step-1 production (cdiblasi 20261116, PR #57)
        "SF_values": [0.84958, 0.81264, 0.81249, 0.84265, 0.89487, 0.93523, 0.95788, 0.97930, 0.99346, 0.99611, 1.00228, 0.99938],
        "SF_errors": [0.01888, 0.01420, 0.01066, 0.00850, 0.00737, 0.00631, 0.00536, 0.00482, 0.00335, 0.00307, 0.00283, 0.00391]
    },
    "2024": {    # Dec 10 2026: re-derived on the new 2024 MC step 1 (PR #63, apuglia 20261111/12), Data unchanged; 5-era rerun (old Nov 7 values in git)
        "SF_values": [0.90096, 0.98556, 0.85008, 0.85034, 0.90311, 0.94274, 0.97149, 0.98708, 0.99655, 0.99667, 0.99987, 0.99887],
        "SF_errors": [0.00589, 0.00504, 0.00328, 0.00258, 0.00222, 0.00191, 0.00163, 0.00149, 0.00102, 0.00107, 0.00094, 0.00096]
    }
}

CreateCorrectionLibfile(SFtrigger)