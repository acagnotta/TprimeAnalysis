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
    "2022": {
        "SF_values": [0.69502, 0.60488, 0.60392, 0.71083, 0.80534, 0.88085, 0.94704, 0.97209, 0.98547, 0.99269, 0.99775, 0.99474],
        "SF_errors": [0.01889, 0.01282, 0.00960, 0.00880, 0.00787, 0.00712, 0.00609, 0.00524, 0.00370, 0.00393, 0.00256, 0.00376]
    },
    "2022EE": {
        "SF_values": [0.94458, 0.92988, 0.89969, 0.91737, 0.94110, 0.96287, 0.97668, 0.98601, 0.99434, 0.99716, 0.99701, 0.99888],
        "SF_errors": [0.01312, 0.00937, 0.00664, 0.00528, 0.00428, 0.00353, 0.00305, 0.00272, 0.00182, 0.00189, 0.00141, 0.00211]
    },
    "2023": {    # Dec 4 2026: re-derived on the new step-1 production (cdiblasi 20261116, PR #57)
        "SF_values": [0.95616, 0.98148, 0.91241, 0.91936, 0.93375, 0.95013, 0.97857, 0.98873, 0.99242, 0.99817, 1.00129, 0.99832],
        "SF_errors": [0.01502, 0.01166, 0.00802, 0.00625, 0.00517, 0.00425, 0.00373, 0.00332, 0.00217, 0.00210, 0.00187, 0.00282]
    },
    "2023postBPix": {    # Dec 4 2026: re-derived on the new step-1 production (cdiblasi 20261116, PR #57)
        "SF_values": [0.84958, 0.81264, 0.81249, 0.84265, 0.89487, 0.93523, 0.95788, 0.97930, 0.99346, 0.99611, 1.00228, 0.99938],
        "SF_errors": [0.01888, 0.01420, 0.01066, 0.00850, 0.00737, 0.00631, 0.00536, 0.00482, 0.00335, 0.00307, 0.00283, 0.00391]
    },
    "2024": {    # Nov 7 2026: re-derived after the lepton-jet cleaning (937a7b7)
        "SF_values": [0.85930, 0.81005, 0.80308, 0.82150, 0.88394, 0.93268, 0.96589, 0.98551, 0.99536, 0.99709, 1.00075, 0.99885],
        "SF_errors": [0.00606, 0.00438, 0.00326, 0.00261, 0.00227, 0.00194, 0.00168, 0.00155, 0.00103, 0.00109, 0.00096, 0.00090]
    }
}

CreateCorrectionLibfile(SFtrigger)