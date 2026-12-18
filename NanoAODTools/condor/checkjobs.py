import subprocess
import re
import os
import sys
import pandas as pd

def get_file_sizes(directory_url, cert_path, ca_path):
    try:
        # Esegui il comando davix-ls per ottenere la lista dei file e le loro dimensioni
        result = subprocess.run([
            'davix-ls', '-l', '-E', cert_path, '--capath', ca_path, directory_url
        ], capture_output=True, text=True, check=True)
        
        # Leggi l'output del comando
        output = result.stdout
        
        # Dichiara un dizionario per contenere i nomi dei file e le loro dimensioni
        file_sizes = {}
        
        # Analizza l'output riga per riga
        for line in output.splitlines():
            # Ignora le righe non relative ai file (come intestazioni o directory)
            if line.endswith('.root') and line:
                parts = line.split()
                # L'ultima parte è il nome del file
                file_name = parts[-1]
                # La quarta parte è la dimensione del file
                file_size = parts[2]
                file_sizes[file_name] = int(file_size)
        
        return file_sizes
    
    except subprocess.CalledProcessError as e:
        print(f"Errore nell'esecuzione di davix-ls: {e}")
        return {}

def _read_root_header_fEND(url, timeout=60):
    # Reads only the first bytes of a ROOT file (header) via xrootd and returns its fEND,
    # i.e. the size the file should have. Returns -1 if it is not a ROOT file, None if it cannot be read.
    import struct
    from XRootD import client
    f = client.File()
    try:
        status, _ = f.open(url, timeout=timeout)
        if not status.ok:
            return None
        status, data = f.read(0, 64, timeout=timeout)
        if not status.ok or data is None or len(data) < 16:
            return None
    finally:
        f.close()
    if data[:4] != b"root":
        return -1
    version = struct.unpack(">i", data[4:8])[0]
    if version >= 1000000:  # large file: 64-bit pointers
        return struct.unpack(">q", data[12:20])[0]
    return struct.unpack(">i", data[12:16])[0]

def get_truncated_files(folder, redirector, file_sizes, nthreads=16):
    # Returns the files on tier that are truncated (size on tier < fEND written in the ROOT header,
    # e.g. a failed transfer) or are not ROOT files. Only the header is read, so it is fast.
    # Files whose header cannot be read (network problems) are NOT flagged, only reported.
    from concurrent.futures import ThreadPoolExecutor
    xrd_folder = folder.replace(redirector, "root://xrootd-cms.infn.it/")
    to_check   = {name: size for name, size in file_sizes.items() if size >= 1000}
    with ThreadPoolExecutor(max_workers=nthreads) as pool:
        fENDs = dict(zip(to_check, pool.map(lambda name: _read_root_header_fEND(xrd_folder+"/"+name), to_check)))
    truncated = []
    for name, fEND in fENDs.items():
        if fEND is None:
            print(f"WARNING: could not read the header of {name}, truncation not checked")
        elif fEND == -1:
            print(f"Corrupted file (not a ROOT file): {name}")
            truncated.append(name)
        elif fEND > to_check[name]:
            print(f"Truncated file: {name}, size on tier {to_check[name]} bytes, should be {fEND}")
            truncated.append(name)
    return truncated

def find_folder(redirector, username, remote_dir, dataset_label, cert_path, ca_path):
    results = subprocess.run([
        'davix-ls', '-E', cert_path, '--capath', ca_path, redirector+"/store/user/"+username+"/"+remote_dir+"/"+dataset_label+"/"
    ], capture_output=True, text=True, check=True)
    subfold = results.stdout.splitlines()
    subfold.sort()
    subfold = subfold[-1]

    return redirector+"/store/user/"+username+"/"+remote_dir+"/"+dataset_label+"/"+subfold

def job_exit_code(job_logFile):
    exit_code = None

    with open(job_logFile, "r") as f:
        lines = f.readlines()

    # Search for the last line with "Normal termination"
    for line in reversed(lines):
        match = re.search(r'return value (\d+)\)', line)
        if match:
            exit_code = int(match.group(1))
            break

    # if exit_code is not None:
    #     print(f"Exit code: {exit_code}")
    # else:
    #     print("No exit code found.")

    return exit_code

def checkSubmitStatus(redirector, username, uid, sample, running_folder, remote_folder_name, proxy):
    import os
    # print("Sample: ", sample.label)
    listoffile = os.listdir(running_folder+"/"+sample.label)

    # check number of total number of files that should have been created
    jobs_total = 0 
    for f in listoffile: 
        if f.startswith("file"):
            n = int(f.split("file")[-1])
            if n>jobs_total: jobs_total = n
    jobs_total += 1


    # check number of files that have been actually created
    davixfolder                     = find_folder(redirector, username, remote_folder_name, sample.label, proxy, "/cvmfs/cms.cern.ch/grid/etc/grid-security/certificates/")
    # print("davixfolder: ", davixfolder)
    file_sizes                      = get_file_sizes(davixfolder, proxy, "/cvmfs/cms.cern.ch/grid/etc/grid-security/certificates/")
    total_files_onTier              = len(file_sizes)
    fileNumbers_onTier              = [int(file_name.split("_")[-1].split(".")[0]) for file_name, file_size in file_sizes.items()]
    truncated_files                 = get_truncated_files(davixfolder, redirector, file_sizes)
    njobs_toResubmit     = 0
    njobs_notFoundOnTier = 0
    njobs_emptyFile      = 0
    jobs_toResubmit_notFoundOnTier = []
    jobs_toResubmit_emptyFile      = []
    for jobNumber in range(jobs_total):
        resubmit_job     = False
        file_name        = f"tree_hadd_{jobNumber}.root"
        if jobNumber not in fileNumbers_onTier:
            # print(f"Job {jobNumber} not found on tier")
            njobs_notFoundOnTier            += 1
            njobs_toResubmit                += 1
            jobs_toResubmit_notFoundOnTier.append(jobNumber)
            resubmit_job                     = True
        else:
            file_size = file_sizes[file_name]
            # empty or truncated/corrupted file (counted together in the "empty" outputs)
            if file_size < 1000 or file_name in truncated_files:
                # print(f"File: {file_name}, Size: {file_size} bytes")
                njobs_emptyFile             += 1
                njobs_toResubmit            += 1
                jobs_toResubmit_emptyFile.append(jobNumber)
                resubmit_job                 = True

        if resubmit_job:
            file_num            = str(jobNumber)
            sample_folder       = running_folder+"/"+sample.label+"/file"+file_num+"/"
            # print("Removing empty file from tier...  "+file_name)
            # print("davix-rm "+davixfolder+"/"+file_name+" -E /tmp/x509up_u"+str(uid)+" --capath /cvmfs/cms.cern.ch/grid/etc/grid-security/certificates/")
            # os.popen("davix-rm "+davixfolder+"/"+file_name+" -E /tmp/x509up_u"+str(uid)+" --capath /cvmfs/cms.cern.ch/grid/etc/grid-security/certificates/")
            # print("Resubmitting...")
            # print("condor_submit "+sample_folder+"condor.sub")
            # os.popen("condor_submit "+sample_folder+"/condor.sub")
            # print("\n")

    return jobs_total, total_files_onTier, njobs_toResubmit, njobs_notFoundOnTier, njobs_emptyFile, jobs_toResubmit_notFoundOnTier, jobs_toResubmit_emptyFile


def summarize_job_status(username, uid, samples, running_folder, remote_folder_name):
    summary = []

    for sample in samples:
        try:
            jobs_total, total_on_tier, to_resubmit, not_found, empty, jobs_toResubmit_notFoundOnTier, jobs_toResubmit_emptyFile = checkSubmitStatus(username, uid, sample, running_folder, remote_folder_name)
            summary.append({
                "Sample": sample.label,
                "Jobs Total": jobs_total,
                "Files on Tier": total_on_tier,
                "To Resubmit": to_resubmit,
                "Not Found on Tier": not_found,
                "Empty Files": empty,
                "Jobs Not Found": jobs_toResubmit_notFoundOnTier,
                "Jobs Empty": jobs_toResubmit_emptyFile,
            })
        except Exception as e:
            summary.append({
                "Sample": sample.label,
                "Jobs Total": "ERROR",
                "Files on Tier": "ERROR",
                "To Resubmit": "ERROR",
                "Not Found on Tier": "ERROR",
                "Empty Files": "ERROR",
                "Jobs Not Found": "ERROR",
                "Jobs Empty": "ERROR",
            })
            print(f"Error processing sample {sample.label}: {e}")

    df = pd.DataFrame(summary)
    return df


def write_jobs_list(sample_dir, name, indices):
    # file indices (one per line) of the jobs of a condor cluster: <sample_dir>/<name>_jobs.txt, read by "queue fileidx from ..." in <name>.sub
    jobs_file = f"{sample_dir}/{name}_jobs.txt"
    with open(jobs_file, "w") as f:
        f.write("".join(f"{i}\n" for i in indices))
    return jobs_file

def submit_jobs_group(sample_dir, indices, name="condor_resubmit", memory=0):
    """Submits the jobs file<i> (i in indices) of the sample in sample_dir (tmp/<sample>) as ONE condor cluster (one job per file),
    with the settings of sample_dir/condor.sub written at submission by postproc_submitter.py: only the queue list changes
    (and request_memory, if memory > 0). Writes <name>.sub and <name>_jobs.txt in sample_dir. Returns the condor_submit output."""
    jobs_file = write_jobs_list(sample_dir, name, indices)
    with open(sample_dir + "/condor.sub", "r") as f:
        lines = f.read().splitlines()
    new_lines = []
    for line in lines:
        key = line.split("=")[0].strip()
        if line.startswith("queue"):
            line = "queue fileidx from " + jobs_file
        elif key == "request_memory" and memory > 0:
            line = f"request_memory          = {memory}"
        new_lines.append(line)
    sub_file = f"{sample_dir}/{name}.sub"
    with open(sub_file, "w") as f:
        f.write("\n".join(new_lines) + "\n")
    result = subprocess.run(["condor_submit", sub_file], capture_output=True, text=True)
    return result.stdout + result.stderr

def check_status_submission(dataset,username, uid, remote_folder_name, redirector,jobs_total, resubmit=False, memory=0):
    davixfolder = find_folder(redirector, username, remote_folder_name, dataset, "/tmp/x509up_u"+str(uid), "/cvmfs/cms.cern.ch/grid/etc/grid-security/certificates/")
    print("davix folder is: ", davixfolder)
    file_sizes = get_file_sizes(davixfolder, "/tmp/x509up_u"+str(uid), "/cvmfs/cms.cern.ch/grid/etc/grid-security/certificates/")
    job_success = 0
    successJobTag_list = []
    
    err_folder = os.environ.get('PWD')+ f"/tmp/{dataset}/condor/error"
    log_folder = os.environ.get('PWD')+ f"/tmp/{dataset}/condor/log"
    out_folder = os.environ.get('PWD')+ f"/tmp/{dataset}/condor/output"
    truncated_files = get_truncated_files(davixfolder, redirector, file_sizes)

    for file_name, file_size in file_sizes.items():

        if file_size >= 1000 and file_name not in truncated_files:
            # job_success += 1
            # print(file_name)
            idx_file = file_name.split("_")[-1].replace('.root','')
            job_success += 1
            # print(idx_file)
            successJobTag_list.append(dataset+"_file"+str(idx_file))

    # one cluster per sample (one proc per file) or, for submissions before the grouping, one cluster per file: the jobs are identified by JobTag
    result = subprocess.run("condor_q -af:h ClusterId ProcId JobStatus JobTag", shell=True, capture_output=True, text=True)
    runningJobId_list, runningJobStatus_list, runningJobTag_list = [], [], []
    failedJobTag_list = []

    for line in result.stdout.splitlines()[1:]:
        clusterId, procId, runStatus, JobTag = line.split()
        jobId = f"{clusterId}.{procId}"
        if JobTag.startswith(dataset+"_file") and JobTag not in successJobTag_list:
            # if JobTag in successJobTag_list:
            #     print("ATTENTION double counting: ", JobTag)
            runningJobId_list.append(jobId)
            runningJobStatus_list.append(runStatus)
            runningJobTag_list.append(JobTag)
    
    failed_jobs_str = ""
    for n in range(jobs_total):
        job_tag = dataset+"_file"+str(n)
        if job_tag not in runningJobTag_list and job_tag not in successJobTag_list:
            failedJobTag_list.append(job_tag)
            failed_jobs_str += f"{job_tag} "
    if len(failedJobTag_list) != 0:
        print("Failed jobs: ", failed_jobs_str)


    job_failed = len(failedJobTag_list)
    print("Running Jobs: " , running_jobs := sum(1 for status in runningJobStatus_list if status == '2'))
    print("Idle Jobs: ", idle_jobs := sum(1 for status in runningJobStatus_list if status == '1'))
    print("Held Jobs: ", held_jobs := sum(1 for status in runningJobStatus_list if status == '5'))
    print("\033[91mJobs failed: {} ({:.2f}%)\033[0m".format(job_failed, (job_failed/jobs_total)*100))
    print("\033[92mJobs succeeded: {} ({:.2f}%)\033[0m\n".format(job_success, (job_success/jobs_total)*100))
    
    held_jobs_str = ''
    if held_jobs >0:
        for job_tag, job_status in zip(runningJobTag_list, runningJobStatus_list):
            if job_status == '5':
                held_jobs_str += f"{job_tag} "
    print("Held Jobs: ", held_jobs_str)
            
    if held_jobs+ job_failed + job_success + running_jobs + idle_jobs != jobs_total:
        print("!!!!!!!! ERROR: FILES MISSING!!!!!")
        sys.exit(1)
    
    if resubmit :
        sample_dir = os.environ.get('PWD') + f"/tmp/{dataset}"

        # held jobs of the sample (e.g. over the memory limit more than 2 times): removed from the queue and resubmitted with the failed ones
        heldJob_list = [(job_id, job_tag) for job_id, job_status, job_tag in zip(runningJobId_list, runningJobStatus_list, runningJobTag_list) if job_status == '5']
        if len(heldJob_list) > 0:
            subprocess.run("condor_rm " + " ".join(job_id for job_id, job_tag in heldJob_list), shell=True, capture_output=True, text=True)
            print(f"{len(heldJob_list)} held jobs removed from the queue, resubmitted with the failed ones")

        indices = []
        for jobTag in failedJobTag_list + [job_tag for job_id, job_tag in heldJob_list]:
            file_label = jobTag.split('_')[-1]      # file<i>
            indices.append(int(file_label.replace("file", "")))

            print("...REMOVING condor log, err and out ", file_label, end="\r")
            subprocess.run(f"rm -f {err_folder}/{dataset}_{file_label}.err",shell=True, capture_output=True, text=True)
            subprocess.run(f"rm -f {log_folder}/{dataset}_{file_label}.log",shell=True, capture_output=True, text=True)
            subprocess.run(f"rm -f {out_folder}/{dataset}_{file_label}.out",shell=True, capture_output=True, text=True)

            # output of the failed job on the tier (< 1000 bytes, not counted as success): removed before the resubmission
            davix_file_label = file_label.replace("file","tree_hadd_") + ".root"
            if davix_file_label in file_sizes.keys():
                result = subprocess.run(f"davix-rm {davixfolder}/{davix_file_label} -E /tmp/x509up_u{uid} --capath /cvmfs/cms.cern.ch/grid/etc/grid-security/certificates/", shell=True, capture_output=True, text=True)
                print(f"REMOVED {davix_file_label} from tier")

        if len(indices) == 0:
            print("Nothing to resubmit\n")
            return
        indices.sort()

        if os.path.exists(sample_dir + "/condor.sub"):
            # ONE condor cluster with the jobs to resubmit (settings of the submission, request_memory changed with --memory)
            out = submit_jobs_group(sample_dir, indices, name="condor_resubmit", memory=memory)
            print(out.strip())
            with open(sample_dir + "/jobsId.txt", "a") as f:
                f.write("\nresubmission: files " + " ".join(str(i) for i in indices) + "\n" + out)
        else:
            # submission before the grouping: one condor.sub per file
            if memory > 0:
                print("WARNING: --memory is not used for the submissions with one condor.sub per file")
            for start in range(0, len(indices), 1000):
                resubmit_string = "".join(f"condor_submit tmp/{dataset}/file{i}/condor.sub; " for i in indices[start:start+1000])
                subprocess.run(resubmit_string, shell=True, capture_output=True, text=True)
        print(f"{len(indices)} jobs have been resubmitted ({job_failed} failed, {len(heldJob_list)} held): files {' '.join(str(i) for i in indices)}\n")

        
