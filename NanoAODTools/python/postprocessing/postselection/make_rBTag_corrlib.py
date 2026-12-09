# Correctionlib file with the normalization factor r of the PNet shape b-tag SF (2022/2023 eras), applied in step 2
# as event weight SFbtag_nominal * rBTag(era, process, nGoodJet).
# r = sum w(without SFbtag) / sum w(with SFbtag) per process and nGoodJet bin, from the json of compute_rBTag.py
# (run with --njet_bins: the bins of the json are the bins of the correction, the last one is ">= N").
# Processes in --flat get their integrated r in every bin (e.g. QCD, too few events per bin).
# --inclusive: every process (signal included) gets the inclusive r of all the backgrounds summed (inclusive_<era> in the json),
#              still per nGoodJet bin; --flat is ignored. Default for 2022/2023 since Dec 2026.
# Keys = process names of step 2 (postSelector.py: sample_process = first token of the process/label):
#   TT, TW, QCD, ZJetsToNuNu, WJets; the T' signal (TprimeToTZ) uses the r of TT.
# type: nominal, up / down = r +/- its (conservative, uncorrelated) statistical error.
#
# usage: python3 make_rBTag_corrlib.py --inclusive --input 2023:<dir>/r_plots_njet0_1_2_3_4_5_6_7/rBTag_2023.json \
#                                      --input 2023postBPix:<...>.json --region btagSFcheck [--out BTagSF-normalization/rBTag.json]
#        per-process r: --flat QCD instead of --inclusive
import os
import json
import argparse
import correctionlib.schemav2 as cs

parser = argparse.ArgumentParser()
parser.add_argument("--input",  action="append", required=True, help="era:path of the rBTag_<era>.json of compute_rBTag.py (one per era)")
parser.add_argument("--region", default="btagSFcheck",          help="region where r is measured")
parser.add_argument("--flat",   default="QCD",                  help="comma-separated processes using their integrated r in every bin")
parser.add_argument("--inclusive", action="store_true",     help="same r for every process: the inclusive r of all the backgrounds, per nGoodJet bin")
parser.add_argument("--out",    default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "BTagSF-normalization", "rBTag.json"))
args = parser.parse_args()

# step-2 process name -> process name in the compute_rBTag.py json
PROCESSES = {"TT": "TT", "TW": "TW", "QCD": "QCD", "ZJetsToNuNu": "ZJetsToNuNu_2jets", "WJets": "WJets_2jets", "TprimeToTZ": "TT"}
flat = [p for p in args.flat.split(",") if p] if not args.inclusive else []


def bin_low(label):
    # "0-1" -> 0, "2" -> 2, ">=6" -> 6
    return int(label.replace(">=", "").split("-")[0])


era_nodes = []
for item in args.input:
    era, path = item.split(":", 1)
    r = json.load(open(path))[args.region]["nGoodJet"]
    edges = None
    proc_nodes = []
    for proc, key in PROCESSES.items():
        d = r[f"inclusive_{era}" if args.inclusive else f"{key}_{era}"]
        labels = list(d["bins"])
        lows = [bin_low(l) for l in labels]
        assert lows == sorted(lows) and labels[-1].startswith(">="), (era, proc, labels)
        e = [float(x) for x in lows] + [float(lows[-1] + 1)]
        assert edges is None or e == edges, (era, proc, e, edges)
        edges = e
        if key.split("_")[0] in flat or proc in flat:
            vals = [d["integrated"]] * len(labels)
        else:
            vals = [d["bins"][l] for l in labels]
        for v, err in vals:
            assert v > 0, (era, proc, vals)
        types = []
        for t, sign in (("nominal", 0), ("up", 1), ("down", -1)):
            types.append({"key": t, "value": cs.Binning(nodetype="binning", input="nGoodJet", edges=edges,
                                                        content=[v + sign * err for v, err in vals], flow="clamp")})
        proc_nodes.append({"key": proc, "value": cs.Category(nodetype="category", input="type", content=types)})
        print(f"{era:13s} {proc:12s} " + "  ".join(f"{l}:{v:.3f}" for l, (v, _) in zip(labels, vals)))
    era_nodes.append({"key": era, "value": cs.Category(nodetype="category", input="process", content=proc_nodes)})

corr = cs.Correction(
    name="rBTag",
    version=1,
    description=f"normalization of the PNet shape b-tag SF: r = sum w(no SFbtag) / sum w(SFbtag), region {args.region}, "
                f"vs nGoodJet (last bin = overflow, clamp); "
                + ("inclusive r (all backgrounds summed), the same for every process" if args.inclusive else
                   f"flat (integrated) r for: {', '.join(flat) or 'none'}; TprimeToTZ uses TT"),
    inputs=[
        cs.Variable(name="era",      type="string", description="2022, 2022EE, 2023, 2023postBPix"),
        cs.Variable(name="process",  type="string", description="step-2 process: TT, TW, QCD, ZJetsToNuNu, WJets, TprimeToTZ"),
        cs.Variable(name="nGoodJet", type="real",   description="number of good jets (step-2 GoodJet_idx)"),
        cs.Variable(name="type",     type="string", description="nominal, up, down (r +/- stat. error)"),
    ],
    output=cs.Variable(name="rBTag", type="real", description="b-tag shape SF normalization factor"),
    data=cs.Category(nodetype="category", input="era", content=era_nodes),
)
cset = cs.CorrectionSet(schema_version=2, corrections=[corr])
os.makedirs(os.path.dirname(args.out), exist_ok=True)
with open(args.out, "w") as f:
    f.write(cset.model_dump_json(indent=1, exclude_unset=True) if hasattr(cset, "model_dump_json") else cset.json(indent=1, exclude_unset=True))
print("written", args.out)
