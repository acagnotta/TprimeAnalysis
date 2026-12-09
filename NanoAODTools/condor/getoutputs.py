# to run from lxplus9
import ROOT, os
# Truncated/corrupted files: do NOT let ROOT try to recover them (TFile::Recover scans the whole
# file over xrootd and hangs for a very long time, ignoring Ctrl+C). They are opened as zombies and skipped.
ROOT.gEnv.SetValue("TFile.Recover", 0)
# Avoid hanging forever on an unresponsive xrootd server
ROOT.gEnv.SetValue("XNet.RequestTimeout", 120)
from checkjobs import *
from PhysicsTools.NanoAODTools.postprocessing.samples.samples import *
from checkjobs import get_file_sizes, find_folder, job_exit_code, checkSubmitStatus
import optparse
import json
from tqdm import tqdm
import sys

usage = 'python3 getoutputs.py -d dataset_name'
parser = optparse.OptionParser(usage)
parser.add_option('-d', '--dat', dest='dat', type=str, default = '', help='Please enter a dataset name')
parser.add_option('-o', '--output', dest='output', type=str, default = 'dict_samples_2022.json', help='Please enter a json output file')
parser.add_option('--tier', dest='tier', type=str, default = 'pisa', help='Please enter location where to write the output file (tier pisa or bari)')
(opt, args) = parser.parse_args()
where_to_read = opt.tier

if where_to_read.lower() =='pisa':
    redirector = "davs://stwebdav.pi.infn.it:8443/cms"
elif where_to_read.lower() =='bari':
    redirector = "davs://webdav.recas.ba.infn.it:8443/cms"
elif where_to_read.lower() == 'legnaro':
    redirector = "davs://t2-xrdcms.lnl.infn.it:2880/pnfs/lnl.infn.it/data/cms"
else:
    print("Please select a valid tier (pisa or bari) OTHERWISE add the correct redirector in the code")
    exit()

#Insert here your uid... you can see it typing echo $uid
username = str(os.environ.get('USER'))
inituser = str(os.environ.get('USER')[0])
uid      = int(os.getuid())
workdir  = "user" if "user" in os.environ.get('PWD') else "work"
proxy    = os.environ.get("X509_USER_PROXY","/tmp/x509up_u" + str(uid))

if(uid == 0):
    print("Please insert your uid")
    exit()
# if not os.path.exists("/tmp/x509up_u" + str(uid)):
#     os.system('voms-proxy-init --rfc --voms cms -valid 192:00')
os.popen("cp "+ proxy + " /afs/cern.ch/user/" + inituser + "/" + username + "/private/x509up")

# insert here the name of output folder
running_folder                      = os.environ.get('PWD') + "/tmp/"
remote_folder_name                  = "Run3Analysis_Tprime"


    
def get_files_on_tier(folder, cert_path, ca_path):
    try:
        command = "davix-ls -E "+cert_path+" --capath "+ca_path+" "+folder
        print(command)
        process = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        output, error = process.communicate()
        output = output.decode('utf-8')

        files = []
        for line in output.splitlines():
            # Ignora le righe non relative ai file (come intestazioni o directory)
            if line.endswith('.root') and line:
                file_name = line
                files.append(file_name)
        
        return files
    
    except subprocess.CalledProcessError as e:
        print(f"Errore nell'esecuzione di davix-ls: {e}")
        return {}


dataset = opt.dat 

if dataset == '':
    print("Please enter a dataset name")
    exit()
elif dataset not in sample_dict.keys():
    print(f"Dataset {dataset} not found")
    exit()
elif dataset in sample_dict.keys():
    if hasattr(sample_dict[dataset], "components"):
        print("---------- Running dataset: ", dataset)
        print("Components: ", [s.label for s in sample_dict[dataset].components])
        samples = sample_dict[dataset].components
    else:
        print("You are running a single sample")
        print("---------- Running sample: ", dataset)
        samples = [sample_dict[dataset]]

out_dict = {}
if hasattr(sample_dict[dataset], "process"):
    out_dict[sample_dict[dataset].process] = {}
else:
    out_dict[dataset] = {}
out_dict[dataset] = {}

outjson = opt.output

if os.path.exists('../python/postprocessing/samples/'+outjson):
    with open('../python/postprocessing/samples/'+outjson, 'r') as json_input:
        json_out = json.load(json_input)
        if hasattr(sample_dict[dataset], "process"):
            if json_out.get(sample_dict[dataset].process) is None:
                json_out[sample_dict[dataset].process] = {}
        elif json_out.get(dataset) is None and not hasattr(sample_dict[dataset], "process"):
            json_out[dataset] = {}
else:
    json_out = {}
    if hasattr(sample_dict[dataset], "process"):
        json_out[sample_dict[dataset].process] = {}
    else:
        json_out[dataset] = {}

for sample in samples:
    print("---------- Running dataset: ", dataset)
    if hasattr(sample, "process"):
        out_dict[sample.process][sample.label] = {}
    else:
        out_dict[sample.label][sample.label] = {}
    if dataset!=sample.label: 
        out_dict[sample.label] = {}
        out_dict[sample.label][sample.label] = {}
    print("---------- Running sample: ", sample.label)
    folder = find_folder(redirector, username, remote_folder_name, sample.label,proxy, "/cvmfs/cms.cern.ch/grid/etc/grid-security/certificates/")
    print("Folder: ", folder)
    
    files_strings   = get_files_on_tier(folder, proxy, "/cvmfs/cms.cern.ch/grid/etc/grid-security/certificates/")
    file_sizes      = get_file_sizes(folder, proxy, "/cvmfs/cms.cern.ch/grid/etc/grid-security/certificates/")
    files_strings   = []

    jobs_total, total_on_tier, to_resubmit, not_found, empty, jobs_toResubmit_notFoundOnTier, jobs_toResubmit_emptyFile = checkSubmitStatus(redirector, username, uid, sample, running_folder, remote_folder_name, proxy)
    for file_name, file_size in file_sizes.items():
        jobNumber        = int(file_name.split("_")[-1].split(".")[0])
        if jobNumber in jobs_toResubmit_emptyFile:
            job_logFile      = "/afs/cern.ch/user/" + inituser + "/" + username + "/TprimeAnalysis/NanoAODTools/condor/tmp/" + sample.label + "/condor/log/" + sample.label + "_file" + str(jobNumber) + ".log"
            job_errFile      = "/afs/cern.ch/user/" + inituser + "/" + username + "/TprimeAnalysis/NanoAODTools/condor/tmp/" + sample.label + "/condor/error/" + sample.label + "_file" + str(jobNumber) + ".err"
            print(f"Excluding File: {file_name}, Size: {file_size} bytes")
            print(f"\t\tcheck the log file: {job_logFile}")
            print(f"\t\tcheck the err file: {job_errFile}")
            continue
        else:
            files_strings.append(file_name)
            
    path_file = folder.replace(redirector, "root://xrootd-cms.infn.it/")
    ntot = []
    out_strings = []
    bad_files = []
    for f in tqdm(files_strings):
        f = path_file+"/"+f
        if not "Data" in sample.label:
            try:
                rootfile = ROOT.TFile.Open(f)
                if not rootfile or rootfile.IsZombie():
                    print("Could not open file (zombie/truncated): ", f)
                    bad_files.append(f)
                    continue
                runstree = rootfile.Get("Runs")
                runstree.GetEntry(0)
                geneventSumw = runstree.genEventSumw
                tree = rootfile.Get("Events")
                tree.GetEntry(0)
                eventweight = abs(tree.Generator_weight)
                n = round(abs(geneventSumw/eventweight))
                out_strings.append(f)   # only after ntot is defined: a NaN genEventSumw makes round() raise -> file skipped, strings and ntot keep the same length
                ntot.append(n)
                rootfile.Close()
            except:
                print("Could not open file: ", f)
                bad_files.append(f)
                continue
            # histo = rootfile.Get("plots/h_genweight")
            # ntot.append(histo.GetBinContent(2))
        else:
            try:
                rootfile = ROOT.TFile.Open(f)
                if not rootfile or rootfile.IsZombie():
                    print("Could not open file (zombie/truncated): ", f)
                    bad_files.append(f)
                    continue
                out_strings.append(f)
                ntot.append(None)
                rootfile.Close()
            except:
                print("Could not open file: ", f)
                bad_files.append(f)
                continue
    if bad_files:
        print(f"Sample {sample.label}: skipped {len(bad_files)}/{len(files_strings)} files:")
        for bf in bad_files:
            print(f"\t{bf}")
    if hasattr(sample, "process"):
        out_dict[sample.process][sample.label] = {'strings': out_strings, "ntot": ntot}
        json_out[sample.process][sample.label] = out_dict[sample.process][sample.label]
    else:
        out_dict[sample.label][sample.label] = {'strings': out_strings, "ntot": ntot}
        json_out[sample.label][sample.label] = out_dict[sample.label][sample.label]

    if json_out.get(sample.label) is None:
        json_out[sample.label] = {}
    if hasattr(sample,"process"):
        json_out[sample.label][sample.label] = out_dict[sample.process][sample.label]
    else:
        json_out[sample.label][sample.label] = out_dict[sample.label][sample.label]
    print(f"Sample {sample.label} done!")
    # print("-----------------------------------------------------")
    # print(out_dict[sample.process][sample.label])
    with open('../python/postprocessing/samples/'+outjson, 'w') as json_output:
        json.dump(json_out, json_output, indent = 2)
print(f"Output written to ../python/postprocessing/samples/{outjson}")
