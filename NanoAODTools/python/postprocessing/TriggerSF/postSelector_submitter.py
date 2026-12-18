import os
import optparse
import sys
import time
import shutil
from PhysicsTools.NanoAODTools.postprocessing.samples.samples import *
import yaml
from pathlib import Path
import shutil
sys.path.append('../')

config = {}
config_paths = os.environ.get('PWD')+'/../config/config.yaml'
if os.path.exists(config_paths):
    with open(config_paths, "r") as _f:
        config = yaml.safe_load(_f) or {}
    print(f"Loaded config file from {config_paths}")
else:
    print(f"Config file not found in {config_paths}, exiting")
    sys.exit(1)


usage               = "python3 postSelector_submitter.py -d dataset_name [--partsize N] [-m s|c|r|h] [--dryrun]"
parser              = optparse.OptionParser(usage)
parser.add_option("-d", "--dat",                    dest="dat",                 type=str,                                                                       help="Please enter a dataset name")
parser.add_option(      '--dryrun',                 dest='dryrun',              action='store_true',    default = False,                                        help='dryrun')
parser.add_option(      '--partsize',               dest='partsize',            type=int,               default = -1,                                           help='split every component in jobs of this number of files (default -1: one job per component, as before); parts in <outfolder>/parts/, merged into plots/ with -m h')
parser.add_option("-m", "--mode",                   dest="mode",                type=str,               default = "s",                                          help='s = submit, c = check (output of every job, jobs in the queue), r = resubmit the failed jobs (no output, not in the queue), h = merge the parts of every component into plots/<sample>.root and plots/<sample>_2D.root (split mode, all parts ok)')
parser.add_option(      '--outfolder',              dest='outfolder',           type=str,               default = "",                                           help='output folder (ending with /), default: config outputfolder/triggerSF_results/<period>')

(opt, args)         = parser.parse_args()
dataset_to_run      = opt.dat
nfiles_max          = 10000#opt.nfiles_max
dryrun              = opt.dryrun

period              = dataset_to_run.split("_")[-1]
if period not in ["2022", "2022EE", "2023", "2023postBPix", "2024"]:
    print("Please select a valid period among: 2022, 2022EE, 2023, 2023postBPix")
    sys.exit(1)
year                = 0
if "2022" in period:
    year            = "2022"
elif "2023" in period:
    year            = "2023"
elif "2024" in period:
    year            = "2024"

dict_samples_file   = config["dict_samples"][year]
if opt.outfolder != "":
    outFolder_path  = opt.outfolder
    if not outFolder_path.endswith("/"):
        outFolder_path += "/"
else:
    outFolder_path  = config["outputfolder"]["triggerSF_results"][period]
print(f"Output folder: {outFolder_path}")
syst_suffix         = "_xTriggerSF"

username        = str(os.environ.get('USER'))
inituser        = str(os.environ.get('USER')[0])
uid             = int(os.getuid())
workdir         = "user" if "user" in os.environ.get('PWD') else "work"
os.popen("cp /tmp/x509up_u" + str(uid) + " /afs/cern.ch/user/" + inituser + "/" + username + "/private/x509up")

def sub_writer(run_folder, log_folder, dataset, syst_suffix):
    f = open(run_folder+"condor.sub", "w")
    f.write("Proxy_filename          = x509up\n")
    f.write("Proxy_path              = /afs/cern.ch/user/" + inituser + "/" + username + "/private/$(Proxy_filename)\n")
    f.write("universe                = vanilla\n")
    f.write("x509userproxy           = $(Proxy_path)\n")
    f.write("use_x509userproxy       = true\n")
    # f.write("should_transfer_files   = YES\n")
    # f.write("when_to_transfer_output = ON_EXIT\n")
    f.write("transfer_input_files    = $(Proxy_path)\n")
    # f.write("transfer_output_remaps  = \""+outname+"_Skim.root=root://eosuser.cern.ch///eos/user/"+inituser + "/" + username+"/DarkMatter/topcandidate_file/"+dat_name+"_Skim.root\"\n")
    # f.write('requirements            = (TARGET.OpSysAndVer =?= "CentOS7")\n')
    f.write("+JobFlavour             = \"testmatch\"\n") # options are espresso = 20 minutes, microcentury = 1 hour, longlunch = 2 hours, workday = 8 hours, tomorrow = 1 day, testmatch = 3 days, nextweek = 1 week
    f.write('+JobTag                 = "'+dataset+syst_suffix+'"\n')
    f.write("executable              = "+run_folder+"runner.sh\n")
    f.write("arguments               = $(Proxy_path)\n")
    #f.write("input                   = input.txt\n")
    f.write("output                  = "+log_folder+"output/postSelector_"+dataset+".out\n")
    f.write("error                   = "+log_folder+"error/postSelector_"+dataset+".err\n")
    f.write("log                     = "+log_folder+"log/postSelector_"+dataset+".log\n")
    f.write("queue\n")
    f.close()

def runner_writer(run_folder, dataset, dict_samples_file, hist_folder, nfiles_max, syst=False, part=None):
    # part = (npart, firstfile, partsize) in split mode: the job writes <hist_folder>/parts/<dataset>_part<npart>[_2D].root itself
    f = open(run_folder+"runner.sh", "w")
    f.write("#!/usr/bin/bash\n")
    f.write("cd /afs/cern.ch/user/" + inituser + "/" + username + "/\n")
    f.write("source analysis_TPrime.sh\n")
    f.write("cd python/postprocessing/TriggerSF/\n")
    if part is not None:
        npart, firstfile, size = part
        f.write(f"python3 postSelector.py -d {dataset} --dict_samples_file {dict_samples_file} --hist_folder {hist_folder} --nfiles_max {nfiles_max} --partsize {size} --firstfile {firstfile} --npart {npart}\n")
        f.write("status=$?\n")
        f.write(f"ls -lthra {hist_folder}parts/{dataset}_part{npart}*.root\n")
        f.write("exit $status\n")
        f.close()
        return
    pycommand = "python3 postSelector.py "+f"-d {dataset} --dict_samples_file {dict_samples_file} --hist_folder {hist_folder} --nfiles_max {nfiles_max} --tmpfold"

    f.write(pycommand+"\n")
    f.write("cp /tmp/"+username+"/"+dataset+"/"+dataset+".root "+hist_folder+"plots/.\n")
    f.write("ls -lthra "+hist_folder+"plots/.\n")
    f.close()


if not os.path.exists("/tmp/x509up_u" + str(uid)):
    print("Please run voms command")
    exit()


######## LAUNCH CONDOR ########
if dataset_to_run == '':
    print("Please enter a dataset name")
    exit()
elif dataset_to_run not in sample_dict.keys():
    print("Dataset not found")
    exit()
elif dataset_to_run in sample_dict.keys():
    if hasattr(sample_dict[dataset_to_run], "components"):
        print("---------- Running dataset: ", dataset_to_run)
        print("Components: ", [s.label for s in sample_dict[dataset_to_run].components])
        samples = sample_dict[dataset_to_run].components
    else:
        print("You are running a single sample")
        print("---------- Running sample: ", dataset_to_run)
        samples = [sample_dict[dataset_to_run]]

print("Samples to run: ", [s.label for s in samples])


import json, math, subprocess
with open(dict_samples_file) as _f:
    files_dict = json.load(_f)

def nfiles_of(label):
    return len(files_dict[label][label]["strings"]) if label in files_dict and label in files_dict[label] else len(files_dict[label]["strings"])

def jobs_of(sample):
    # [(job name, part)], part = None (one job for the component) or (npart, firstfile, partsize)
    if opt.partsize < 1:
        return [(sample.label, None)]
    n = nfiles_of(sample.label)
    return [(f"{sample.label}_part{k}", (k, k*opt.partsize, opt.partsize)) for k in range(math.ceil(n/opt.partsize))]

def outputs_of(sample, part):
    if part is None:
        return [outFolder_path+"plots/"+sample.label+".root"]
    return [outFolder_path+f"parts/{sample.label}_part{part[0]}{x}.root" for x in ["", "_2D"]]

def output_ok(path):
    if not os.path.exists(path):
        return False
    f = ROOT.TFile.Open(path)
    ok = f is not None and not f.IsZombie() and not f.TestBit(ROOT.TFile.kRecovered) and len(f.GetListOfKeys()) > 0
    if f: f.Close()
    return ok

def submit(sample, jobname, part):
    condor_subfolder        = os.environ.get('PWD') + "/condor/" + jobname + syst_suffix + "/"
    log_folder              = condor_subfolder + "condor/"
    for sub in ["output/", "error/", "log/"]:
        shutil.rmtree(log_folder+sub, ignore_errors=True)
        os.makedirs(log_folder+sub)
    runner_writer(condor_subfolder, sample.label, dict_samples_file, outFolder_path, nfiles_max, part=part)
    sub_writer(condor_subfolder, log_folder, jobname, syst_suffix)
    if not dryrun:
        os.popen("condor_submit " + condor_subfolder + "condor.sub")
    time.sleep(2)

mode = opt.mode
if mode in ["c", "r", "h"]:
    import ROOT
    q = subprocess.run("condor_q " + username + " -af JobTag JobStatus", shell=True, capture_output=True, text=True).stdout.split("\n")
    in_queue = {l.split()[0]: l.split()[1] for l in q if l.strip()}

summary = {"ok": 0, "failed": 0, "idle": 0, "running": 0, "held": 0}
failed  = []
for sample in samples:
    jobs = jobs_of(sample)
    if mode == "s":
        print(f"{sample.label}: {len(jobs)} job(s)" + (f" of {opt.partsize} files" if opt.partsize > 0 else ""))
        for jobname, part in jobs:
            submit(sample, jobname, part)
        continue
    if mode in ["c", "r"]:
        for jobname, part in jobs:
            st = in_queue.get(jobname + syst_suffix)
            if st is not None:
                summary[{"1": "idle", "2": "running", "5": "held"}.get(st, "running")] += 1
            elif all(output_ok(o) for o in outputs_of(sample, part)):
                summary["ok"] += 1
            else:
                summary["failed"] += 1
                failed.append((sample, jobname, part))
    if mode == "h":
        if opt.partsize < 1:
            print("-m h needs --partsize (the same of the submission)"); sys.exit(1)
        parts = [o for _, part in jobs for o in outputs_of(sample, part)]
        if not all(output_ok(o) for o in parts):
            print(f"ERROR: {sample.label}: not all the {len(jobs)} parts are ok, not merged (run -m c / -m r)"); continue
        os.makedirs(outFolder_path+"plots/", exist_ok=True)
        tmpdir = f"/tmp/{username}/trigmerge_{sample.label}/"
        os.makedirs(tmpdir, exist_ok=True)
        for x in ["", "_2D"]:
            inputs = [outFolder_path+f"parts/{sample.label}_part{k}{x}.root" for k in range(len(jobs))]
            local  = tmpdir+sample.label+x+".root"
            if subprocess.run(["hadd", "-f", local] + inputs, capture_output=True).returncode != 0:
                print(f"ERROR: hadd failed for {sample.label}{x}"); sys.exit(1)
            shutil.copy(local, outFolder_path+"plots/"+sample.label+x+".root")
            print(f"merged {len(inputs)} parts -> {outFolder_path}plots/{sample.label}{x}.root")
        shutil.rmtree(tmpdir, ignore_errors=True)

if mode in ["c", "r"]:
    print("ok: {ok}  failed: {failed}  idle: {idle}  running: {running}  held: {held}".format(**summary))
    for sample, jobname, part in failed:
        print(f"  failed: {jobname}")
    if mode == "r":
        for sample, jobname, part in failed:
            submit(sample, jobname, part)
        print(f"resubmitted {len(failed)} job(s)")
