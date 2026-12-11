import os
import optparse
import sys
import time
from PhysicsTools.NanoAODTools.postprocessing.samples.samples import *
from PhysicsTools.NanoAODTools.postprocessing.get_file_fromdas import *
from checkjobs import get_file_sizes, find_folder, check_status_submission, write_jobs_list
from config import models # import machine learning models dictionary from config.py

usage = 'python3 postproc_submitter.py -d dataset_name'
parser = optparse.OptionParser(usage)
parser.add_option('-d', '--dat', dest='dat', type=str, default = '', help='Please enter a dataset name')
parser.add_option('--tier', dest='tier', type=str, default = 'pisa', help='Please enter location where to write the output file (tier pisa or bari)')
parser.add_option('--syst', dest='syst', action='store_true', default=False, help='calculate jerc')
parser.add_option('--nominal', dest='nominal', action='store_true', default=False, help='JME nominal only (lighter and faster than --syst): CMSJMECalculators writes only the *_nominal branches and the top candidates have only the nominal scenario, enough for postSelector.py without --syst')
parser.add_option('--memory', dest='memory', type=int, default=0, help='request_memory of the condor jobs in MB (submission default: 9000 = 3 cores with --syst, 3000 = 1 core otherwise; lxplus gives 3 GB per core; resubmission default: the value of the submission)')
parser.add_option('--dryrun', dest='debug', action='store_true', default=False, help='dryrun')
# parser.add_option('-w', '--write', dest='write', type=str, default = 'tier', help='Please enter location where to write the output file (eos or tier)')
parser.add_option('-s', '--submit', dest='submit', action='store_true', default=False, help='submit jobs')
parser.add_option('-r', '--resubmit', dest='resubmit', action='store_true', default=False, help='resubmit failed jobs')
parser.add_option('--status', dest='status', action='store_true', default=False, help='check jobs status')
parser.add_option('--delete', dest='delete_files', action='store_true', default=False, help='delete files from tier for jobs with davix errors during resubmission')
(opt, args) = parser.parse_args()
debug = opt.debug 
submit = opt.submit
resubmit = opt.resubmit
status = opt.status
calculate_systematics = opt.syst
only_nominal = opt.nominal
if calculate_systematics and only_nominal:
    print("Please choose either --syst or --nominal")
    exit()
use_jme = calculate_systematics or only_nominal     # CMSJMECalculators + *_syst top modules (all the variations with --syst, nominal only with --nominal)
# lxplus batch: 3 GB per core, a larger request_memory is rounded up to a multiple of 3000 MB with as many cores (4000 MB -> 2 cores, 6000 MB)
request_memory = opt.memory if opt.memory > 0 else (9000 if calculate_systematics else 3000)
where_to_write = opt.tier
delete_files = opt.delete_files

if where_to_write.lower() =='pisa':
    redirector = "davs://stwebdav.pi.infn.it:8443/cms"
elif where_to_write.lower() =='bari':
    redirector = "davs://webdav.recas.ba.infn.it:8443/cms"
elif where_to_write.lower() == 'legnaro':
    redirector = "davs://t2-xrdcms.lnl.infn.it:2880/pnfs/lnl.infn.it/data/cms"
else:
    print("Please select a valid tier (pisa or bari) OTHERWISE add the correct redirector in the code")
    exit()

#Insert here your uid... you can see it typing echo $uid
username = str(os.environ.get('USER'))
inituser = str(os.environ.get('USER')[0])
uid      = int(os.getuid())
workdir  = "user" if "user" in os.environ.get('PWD') else "work"
name_main_folder = "TprimeAnalysis" if "TprimeAnalysis" in os.environ.get('PWD') else "Analysis"

if(uid == 0):
    print("Please insert your uid")
    exit()
if not os.path.exists("/tmp/x509up_u" + str(uid)):
    os.system('voms-proxy-init --rfc --voms cms -valid 192:00')
os.popen("cp /tmp/x509up_u" + str(uid) + " /afs/cern.ch/user/" + inituser + "/" + username + "/private/x509up")


# insert here the name of output folder
remote_folder_name = "Run3Analysis_Tprime"

print("\033[92m\n\n######################## POSTPROC SUBMITTER ########################\033[0m")
print("Launching crab script for dataset: ", opt.dat)

def davix_mkdir(url):
    # creates a folder on the tier (not the missing parents): returns "created", "exists" (HTTP 405 "File Exist": the folder is
    # already there, fine) or the davix error. 2>&1: davix writes the errors on stderr
    res = os.popen("davix-mkdir {} -E /tmp/x509up_u{} --capath /cvmfs/cms.cern.ch/grid/etc/grid-security/certificates/ 2>&1".format(url, str(uid))).read()
    if "Error:" not in res:
        return "created"
    if "HTTP 405" in res or "File Exist" in res:
        return "exists"
    return res.strip()

if submit:
    print("\nRemote folder name (tier): ", remote_folder_name)
    if not debug:
        res0 = davix_mkdir("{}/store/user/{}/{}/".format(redirector, username, remote_folder_name))
        if res0 in ["created", "exists"]:
            print("          {}/store/user/{}/{} {}".format(redirector, username, remote_folder_name, "CREATED" if res0 == "created" else "already exists"))
        else:
            print("\033[91mERROR: {}/store/user/{}/{} NOT CREATED (does /store/user/{}/ exist on the tier?): {}\033[0m".format(redirector, username, remote_folder_name, username, res0))

def write_crab_script(sample, file, modules, run_folder, calculate_systematics, year, debug):
    f = open(run_folder+"/crab_script.py", "w")
    f.write("#!/usr/bin/env python3\n")
    f.write("import time\n")
    f.write("t_start = time.time() # job timing: total (imports + setup + PostProcessor) and PostProcessor only\n")
    f.write("print('START :', time.strftime('%Y-%m-%d %H:%M:%S'))\n")
    f.write("import os\n")
    f.write("from PhysicsTools.NanoAODTools.postprocessing.framework.postprocessor import *\n")
    f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.common.JetVetoMaps_run3 import *\n")
    f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.common.MCweight_writer import *\n")
    f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.common.MET_Filter import *\n")
    f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.common.JetVetoMaps_run3 import *\n")
    f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.common.preselection import *\n")
    f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.common.BTagSF import *\n")
    f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.common.PUreweight import *\n") 
    f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.common.GenPart_MomFirstCp import *\n")
    f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.common.nanoprepro_v2 import *\n")
    if year in [2022,2023,2024] and calculate_systematics:
        f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.common.nanoTopcandidate_v2_syst import *\n")
        f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.common.nanoTopEvaluate_MultiScore_v2_syst import *\n")
    else:
        f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.common.nanoTopcandidate_v2 import *\n")
        f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.common.nanoTopEvaluate_MultiScore_v2 import *\n")

    f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.common.globalvar import *\n")
    f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.common.SampleIdx import *\n")
    f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.common.lumiMask import *\n")
    f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.jme.CMSJMECalculators_module import *\n")
    f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.jme.CMSJMECalculatorsHelper import *\n")
    if year in [2024]:
        f.write("from PhysicsTools.NanoAODTools.postprocessing.modules.jme.jetId import *\n")
    f.write("from CMSJMECalculators import loadJMESystematicsCalculators\n")
    f.write("from CMSJMECalculators.utils import (\n")
    f.write("    toRVecFloat,\n")
    f.write("    toRVecInt,\n")
    f.write("    getJetMETArgs,\n")
    f.write("    getFatJetArgs,\n")
    f.write(")\n")
    f.write("from CMSJMECalculators import config as calcConfigs\n")
    f.write("loadJMESystematicsCalculators()\n")

    year = str(sample.year)
    if sample.year==2022:
        if "EE" in sample.label:
            year_tag = "\""+year+"EE\""
        else:
            year_tag = "\""+year+"\""
    elif sample.year==2023:
        if "postBPix" in sample.label:
            year_tag = "\""+year+"postBPix\""
        else:
            year_tag = "\""+year+"\""
    else:
        year_tag = year
    
    if debug:
        extra_str=", maxEntries=100"
    else:
        extra_str=""
    if isMC:
        f.write(f"p=PostProcessor('.', ['root://cms-xrd-global.cern.ch/{file}'], '', modules=[{modules}], provenance=True, fwkJobReport=False, histFileName='hist.root', histDirName='plots', outputbranchsel='/afs/cern.ch/{workdir}/{inituser}/{username}/{name_main_folder}/NanoAODTools/scripts/keep_and_drop.txt'{extra_str})\n")# haddFileName='"+sample.label+".root'

    else:
        f.write(f"p=PostProcessor('.', ['root://cms-xrd-global.cern.ch/{file}'], '', modules=[{modules}], provenance=True, fwkJobReport=False, histFileName='hist.root', histDirName='plots', outputbranchsel='/afs/cern.ch/{workdir}/{inituser}/{username}/{name_main_folder}/NanoAODTools/scripts/keep_and_drop.txt'{extra_str})\n")#

    f.write("t_run = time.time()\n")
    f.write("p.run()\n")
    f.write("t_end = time.time()\n")
    f.write("print('END   :', time.strftime('%Y-%m-%d %H:%M:%S'))\n")
    f.write("def hms(seconds): # 360.6 -> '0h 06m 01s'\n")
    f.write("    seconds = int(round(seconds))\n")
    f.write("    return '%dh %02dm %02ds' % (seconds // 3600, (seconds % 3600) // 60, seconds % 60)\n")
    f.write("print('TIME setup (imports, calculators, models) : %8.1f s = %s' % (t_run - t_start, hms(t_run - t_start)))\n")
    f.write("print('TIME PostProcessor run                    : %8.1f s = %s' % (t_end - t_run,   hms(t_end - t_run)))\n")
    f.write("print('TIME total crab_script                    : %8.1f s = %s' % (t_end - t_start, hms(t_end - t_start)))\n")
    f.write("print('DONE')\n")
    f.close()

def sub_writer(sample_run_folder, log_folder, sample_label, njobs, memory):
    # ONE condor cluster per sample: one job (proc) per file, the job of the file i runs <sample_run_folder>/file<i>/runner.sh.
    # The file indices are in <sample_run_folder>/condor_jobs.txt (queue ... from); JobTag (<sample>_file<i>, used by --status and -r)
    # and the out/err/log file names are per file, as with one cluster per file.
    # -r resubmits the failed files with a copy of this condor.sub (only the queue list, and request_memory with --memory, change)
    jobs_file = write_jobs_list(sample_run_folder, "condor", range(njobs))
    f = open(sample_run_folder+"/condor.sub", "w")
    f.write("Proxy_filename          = x509up\n")
    f.write("Proxy_path              = /afs/cern.ch/user/" + inituser + "/" + username + "/private/$(Proxy_filename)\n")
    f.write("universe                = vanilla\n")
    f.write("x509userproxy           = $(Proxy_path)\n")
    f.write("use_x509userproxy       = true\n")
    # f.write("should_transfer_files   = YES\n")
    # f.write("when_to_transfer_output = ON_EXIT\n")
    f.write("transfer_input_files    = $(Proxy_path)\n")
    #f.write("transfer_output_remaps  = \""+outname+"_Skim.root=root://eosuser.cern.ch///eos/user/"+inituser + "/" + username+"/DarkMatter/topcandidate_file/"+dat_name+"_Skim.root\"\n")
    f.write("+JobFlavour             = \"nextweek\"\n") # options are espresso = 20 minutes, microcentury = 1 hour, longlunch = 2 hours, workday = 8 hours, tomorrow = 1 day, testmatch = 3 days, nextweek     = 1 week
    f.write("batch_name              = "+sample_label+"\n")
    f.write('+JobTag                 = "'+sample_label+'_file$(fileidx)"\n')
    f.write("request_memory          = "+str(memory)+"\n")
    # held for memory (HoldReasonCode 34, over the cgroup limit): released automatically, at most 2 times
    f.write("periodic_release        = (HoldReasonCode == 34) && (NumJobStarts < 3)\n")
    f.write("executable              = "+sample_run_folder+"/file$(fileidx)/runner.sh\n")
    f.write("arguments               = $(Proxy_path)\n")
    #f.write("input                   = input.txt\n")
    f.write("output                  = "+log_folder+"/output/"+sample_label+"_file$(fileidx).out\n")
    f.write("error                   = "+log_folder+"/error/"+sample_label+"_file$(fileidx).err\n")
    f.write("log                     = "+log_folder+"/log/"+sample_label+"_file$(fileidx).log\n")
    f.write("queue fileidx from "+jobs_file+"\n")
    f.close()

def runner_writer(folder, i, remote_folder_name, sample_folder, launchtime, outfolder):
    f = open(folder+"/runner.sh", "w")
    f.write("#!/bin/bash\n")
    f.write("cd /afs/cern.ch/user/" + inituser + "/" + username + "/\n")
    f.write("source analysis_TPrime.sh\n")
    f.write("mkdir -p "+outfolder+"\n")
    f.write("cd "+outfolder+"\n")
    f.write("pwd\n")
    f.write("python3 "+folder+"/crab_script.py\n")
    f.write("pwd\n")
    # one input file per job: hadd directly from the PostProcessor output (*_Skim.root, no tree.root copy) and remove it only if hadd succeeded (less disk on the worker)
    f.write("hadd -f tree_hadd_"+str(i)+".root *_Skim.root hist.root && rm -f *_Skim.root\n")
    f.write("pwd\n")
    f.write("davix-put tree_hadd_{}.root {}/store/user/{}/{}/{}/{}/tree_hadd_{}.root -E $1 --capath /cvmfs/cms.cern.ch/grid/etc/grid-security/certificates/\n".format(str(i), redirector, username, remote_folder_name, sample_folder, launchtime, str(i)))
    f.close()

dataset_to_run = opt.dat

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

running_folder = os.environ.get('PWD')+"/tmp/"
if not os.path.exists(running_folder):
    os.makedirs(running_folder)


if submit:
    print("\n################################################ SUBMITTING mode")
    launchtime = time.strftime("%Y%m%d_%H%M%S") #"20240704_122343" ho sottomesso diversi job con lo stesso launchtime
    for sample in samples:
        if sample.year in [2018,2022,2023]:
            nanoaod_version = 12
        elif sample.year in [2024]:
            nanoaod_version = 15

        running_subfolder = running_folder + "/" + sample.label
        if not os.path.exists(running_subfolder):
            os.makedirs(running_subfolder)
        if not os.path.exists(running_subfolder+"/condor/output"):
            os.makedirs(running_subfolder+"/condor/output")
        if not os.path.exists(running_subfolder+"/condor/error"):
            os.makedirs(running_subfolder+"/condor/error")
        if not os.path.exists(running_subfolder+"/condor/log"):
            os.makedirs(running_subfolder+"/condor/log")

        sample_folder = sample.label
        if not debug: 
            # <sample>/ (already there if the sample was submitted before: fine) and <sample>/<launchtime>/, where the jobs write
            for folder in [sample_folder, sample_folder+"/"+launchtime]:
                res = davix_mkdir("{}/store/user/{}/{}/{}/".format(redirector, username, remote_folder_name, folder))
                if res in ["created", "exists"]:
                    print("Folder : {}/store/user/{}/{}/{}/ {}".format(redirector, username, remote_folder_name, folder, "created" if res == "created" else "already exists"))
                else:
                    print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! CREATE THIS FOLDER MANUALLY !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
                    print("Folder : {}/store/user/{}/{}/{}/   NOT CREATED: {}".format(redirector, username, remote_folder_name, folder, res))
                    print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")

        outfolder_tmp = "/tmp/"+username+"/"
        outfolder_crabscript = outfolder_tmp+sample.label+"/"

        if "Data" in sample.label:
            isMC = False
        else:
            isMC = True

        modelMix_path = models["TopMixed_"+str(sample.year)]
        modelRes_path = models["TopResolved_"+str(sample.year)]
        if isMC:
            if sample.year == 2018:
                modules = "MCweight_writer(), MET_Filter(year = "+str(sample.year)+"), preselection(), GenPart_MomFirstCp(flavour='-5,-4,-3,-2,-1,1,2,3,4,5,6,-6,24,-24'), nanoprepro(),nanoTopcand(isMC=1), globalvar(), nanoTopevaluate_MultiScore(year = "+str(sample.year)+", modelMix_path='"+modelMix_path+"', modelRes_path='"+modelRes_path+"')"
            elif sample.year in [2022,2023,2024]:
                modules_list = []

                modules_list.append(f'MCweight_writer()')
                modules_list.append(f'MET_Filter(year={sample.year})')
                if sample.year in [2024]:
                    modules_list.append(f'jetId(year={sample.year},EE={sample.EE})')
                modules_list.append(f'JetVetoMaps_run3(year={sample.year},EE={sample.EE})')
                modules_list.append(f'preselection()')
                modules_list.append(f'PUreweight(year={sample.year},EE={sample.EE})')
                if sample.year not in [2024]:
                    modules_list.append(f'BTagSF(year={sample.year},EE={sample.EE})')
                if use_jme:
                    # for each object (MET: isT1SmearedMET=True, jet smearing propagated to the Type-1 MET): calculator with split JER (nominal, JES, jer0...jer5) + calculator with splitJER=False writing only the unsplit jerup/jerdown (same seed -> same nominal)
                    # --nominal: only the first calculator of each object, writing only the nominal (same nominal as with --syst)
                    onlyNom = ',onlyVariations=["nominal"]' if only_nominal else ''
                    modules_list.append(f'CMSJMECalculators(configcreate(isMC={isMC},year={sample.year},EE={sample.EE},runPeriod=".",jetType="AK4PFPuppi",forMET=False,doJer=True,splitJER=True),jetType="AK4PFPuppi",isMC={isMC},forMET=False,PuppiMET=False,addHEM2018Issue=False,NanoAODv={nanoaod_version}{onlyNom})')
                    if calculate_systematics:
                        modules_list.append(f'CMSJMECalculators(configcreate(isMC={isMC},year={sample.year},EE={sample.EE},runPeriod=".",jetType="AK4PFPuppi",forMET=False,doJer=True,splitJER=False),jetType="AK4PFPuppi",isMC={isMC},forMET=False,PuppiMET=False,addHEM2018Issue=False,NanoAODv={nanoaod_version},onlyVariations=["jerup","jerdown"])')
                    modules_list.append(f'CMSJMECalculators(configcreate(isMC={isMC},year={sample.year},EE={sample.EE},runPeriod=".",jetType="AK8PFPuppi",forMET=False,doJer=True,splitJER=True),jetType="AK8PFPuppi",isMC={isMC},forMET=False,PuppiMET=False,addHEM2018Issue=False,NanoAODv={nanoaod_version}{onlyNom})')
                    if calculate_systematics:
                        modules_list.append(f'CMSJMECalculators(configcreate(isMC={isMC},year={sample.year},EE={sample.EE},runPeriod=".",jetType="AK8PFPuppi",forMET=False,doJer=True,splitJER=False),jetType="AK8PFPuppi",isMC={isMC},forMET=False,PuppiMET=False,addHEM2018Issue=False,NanoAODv={nanoaod_version},onlyVariations=["jerup","jerdown"])')
                    modules_list.append(f'CMSJMECalculators(configcreate(isMC={isMC},year={sample.year},EE={sample.EE},runPeriod=".",jetType="AK4PFPuppi",forMET=True,doJer=True,splitJER=True,isT1SmearedMET=True),jetType="AK4PFPuppi",isMC={isMC},forMET=True,PuppiMET=True,addHEM2018Issue=False,NanoAODv={nanoaod_version}{onlyNom})')
                    if calculate_systematics:
                        modules_list.append(f'CMSJMECalculators(configcreate(isMC={isMC},year={sample.year},EE={sample.EE},runPeriod=".",jetType="AK4PFPuppi",forMET=True,doJer=True,splitJER=False,isT1SmearedMET=True),jetType="AK4PFPuppi",isMC={isMC},forMET=True,PuppiMET=True,addHEM2018Issue=False,NanoAODv={nanoaod_version},onlyVariations=["jerup","jerdown"])')
                # JES/JER scenarios of the top candidates (with --syst/--nominal: *_syst modules + CMSJMECalculators branches);
                # top_scenarios is defined in CMSJMECalculatorsHelper, imported by crab_script.py
                if calculate_systematics:
                    eraTag = str(sample.year)
                    if sample.year == 2022 and sample.EE: eraTag += "EE"
                    if sample.year == 2023 and sample.EE: eraTag += "BPix"
                    topScenarios = f',scenarios=top_scenarios("{eraTag}")'
                elif only_nominal:
                    topScenarios = ',scenarios=["nominal"]'
                else:
                    topScenarios = ''
                modules_list.append(f'GenPart_MomFirstCp(flavour="-5,-4,-3,-2,-1,1,2,3,4,5,6,-6,24,-24")')
                modules_list.append(f'nanoprepro()')
                modules_list.append(f'nanoTopcand(isMC={isMC}{topScenarios})')
                modules_list.append(f'globalvar()')
                modules_list.append(f'nanoTopevaluate_MultiScore(year={sample.year},modelMix_path="{modelMix_path}",modelRes_path="{modelRes_path}"{topScenarios})')

        else:
            if sample.year==2018:
                modules = "lumiMask(year = "+str(sample.year)+"), MET_Filter(year = "+str(sample.year)+"), preselection(), nanoTopcand(isMC=0), globalvar(), nanoTopevaluate_MultiScore(isMC=0, year = "+str(sample.year)+", modelMix_path='"+modelMix_path+"', modelRes_path='"+modelRes_path+"')"
            elif sample.year in [2022,2023,2024]:
                modules_list = []

                modules_list.append(f'lumiMask(year={sample.year})')
                if sample.year in [2024]:
                    modules_list.append(f'jetId(year={sample.year},EE={sample.EE})')
                modules_list.append(f'MET_Filter(year={sample.year})')
                modules_list.append(f'JetVetoMaps_run3(year={sample.year},EE={sample.EE})')
                modules_list.append(f'preselection()')
                if use_jme:     # data: only the nominal (JEC) in any case
                    modules_list.append(f'CMSJMECalculators(configcreate(isMC={isMC},year={sample.year},EE={sample.EE},runPeriod="{sample.runP}",jetType="AK4PFPuppi",forMET=False,doJer=True),jetType="AK4PFPuppi",isMC={isMC},forMET=False,PuppiMET=False,addHEM2018Issue=False,NanoAODv={nanoaod_version})')
                    modules_list.append(f'CMSJMECalculators(configcreate(isMC={isMC},year={sample.year},EE={sample.EE},runPeriod="{sample.runP}",jetType="AK8PFPuppi",forMET=False,doJer=True),jetType="AK8PFPuppi",isMC={isMC},forMET=False,PuppiMET=False,addHEM2018Issue=False,NanoAODv={nanoaod_version})')
                    modules_list.append(f'CMSJMECalculators(configcreate(isMC={isMC},year={sample.year},EE={sample.EE},runPeriod="{sample.runP}",jetType="AK4PFPuppi",forMET=True,doJer=True),jetType="AK4PFPuppi",isMC={isMC},forMET=True,PuppiMET=True,addHEM2018Issue=False,NanoAODv={nanoaod_version})')
                modules_list.append(f'nanoTopcand(isMC={isMC})')
                modules_list.append(f'globalvar()')
                modules_list.append(f'nanoTopevaluate_MultiScore(isMC={isMC},year={sample.year},modelMix_path="{modelMix_path}",modelRes_path="{modelRes_path}")')

        if sample.year in [2022,2023,2024]:
            modules = ", ".join(modules_list)
        files = get_files_string(sample)
        if debug: files = files[:1]
        print(len(files))
        if len(files) == 0:
            print(f"\033[91mERROR: no files found on DAS for {sample.label} ({sample.dataset}): dasgoclient in the PATH? valid proxy? -> not submitted\033[0m\n")
            continue

        for i, f in enumerate(files):
            print("....preparing file", i, end='\r')
            outfolder_crabscript_i = outfolder_tmp+sample.label+"/file"+str(i)+"/"
            running_subfolder_file = running_subfolder + "/file" + str(i)
            if not os.path.exists(running_subfolder_file):
                os.makedirs(running_subfolder_file)
            write_crab_script(sample, f, modules, running_subfolder_file, use_jme, sample.year, debug)
            runner_writer(running_subfolder_file, i, remote_folder_name, sample_folder, launchtime, outfolder_crabscript_i)
            if os.path.exists(running_subfolder_file+"/condor.sub"):     # per-file condor.sub of a submission before the grouping: not used anymore
                os.remove(running_subfolder_file+"/condor.sub")
        # one condor cluster for all the files of the sample
        sub_writer(running_subfolder, running_subfolder+"/condor", sample.label, len(files), request_memory)
        print(f"condor.sub: {running_subfolder}/condor.sub ({len(files)} jobs, request_memory {request_memory} MB)")
        if not debug:
            out = os.popen("condor_submit " + running_subfolder + "/condor.sub 2>&1").read()
            print(out.strip())
            with open(running_subfolder+"/jobsId.txt", "a") as file:
                file.write(f"\n{launchtime} submission: files 0-{len(files)-1}\n" + out)
        print("##########################################################################")
        print("\033[92mSUBMITTED\033[0m" if not debug else "\033[93mDRYRUN (not submitted)\033[0m", sample.label)
        print("##########################################################################\n")


if status: 
    print("\n################################################ STATUS mode")
    
    for sample in samples:
        print(f"Sample: {sample.label}")
        listoffile = os.listdir(running_folder+"/"+sample.label)
        jobs_total = 0 
        for f in listoffile: 
            if f.startswith("file"):
                n = int(f.split("file")[-1])
                if n>jobs_total: jobs_total = n
        jobs_total += 1
        print(f"Total number of jobs:               {jobs_total}")
        check_status_submission(sample.label,username, uid, remote_folder_name, redirector,jobs_total, resubmit = False)
        files = get_files_string(sample)
        # print(len(files))
        if len(files)!=jobs_total:
            print("\n############## ATTENTION NOT ALL JOB SUBMITTED!")

if resubmit:
    print("\n################################################ RESUBMIT mode")
    
    for sample in samples:
        print(f"Sample: {sample.label}")
        listoffile = os.listdir(running_folder+"/"+sample.label)
        jobs_total = 0 
        for f in listoffile: 
            if f.startswith("file"):
                n = int(f.split("file")[-1])
                if n>jobs_total: jobs_total = n
        jobs_total += 1
        print(f"Total number of jobs:               {jobs_total}")
        check_status_submission(sample.label,username, uid, remote_folder_name, redirector,jobs_total, resubmit = True, memory = opt.memory)
