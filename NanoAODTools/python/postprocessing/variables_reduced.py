# Reduced varfile for step 2 (--varfile ../variables_reduced.py): all the regions of variables.py, only the variables used by
# the statistical analysis and the MET checks, MT_T and PuppiMET_T1_pt_nominal. Much faster and lighter than the full
# variables.py, especially with --syst --splitJEC (e.g. the Dec 2026 productions run<era>_Dec2026_NoTrotaSF_*, 2023 and 2023postBPix).
import os
import importlib.util

_spec = importlib.util.spec_from_file_location("variables_full", os.path.join(os.path.dirname(os.path.abspath(__file__)), "variables.py"))
_full = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_full)

requirements = _full.requirements
regions      = _full.regions
vars         = [v for v in _full.vars if v._name in ("MT_T", "PuppiMET_T1_pt_nominal")]
vars2D       = []
