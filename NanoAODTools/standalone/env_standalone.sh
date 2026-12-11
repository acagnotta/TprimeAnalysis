#!/bin/bash

# Please setup python 2.7 and ROOT into your environment first

CWD=$PWD
if [ ${BASH_SOURCE[0]:0:1} == "/" ]; then
    FULLPATH=${BASH_SOURCE[0]}
else
    FULLPATH=$PWD/${BASH_SOURCE[0]}
fi
cd ${FULLPATH/%env_standalone.sh/}/..

if [ -f standalone/env_standalone.sh ]; then
    # build/lib/python/PhysicsTools/NanoAODTools -> python makes the code importable as PhysicsTools.NanoAODTools.
    # build/ is not tracked by git (.gitignore): in a checkout made when it was tracked, a git pull or checkout deletes
    # the link, so it is (re)created here whenever it is missing, also by the condor jobs (they source this file).
    # ln -n without -f: jobs starting together never replace (nor follow, creating python/python) a link made by another job, the ones losing the race just fail to create it
    if [ ! -e build/lib/python/PhysicsTools/NanoAODTools ] && [ ! -L build/lib/python/PhysicsTools/NanoAODTools ]; then
        mkdir -p build/lib/python/PhysicsTools
        ln -sn ../../../../python build/lib/python/PhysicsTools/NanoAODTools 2>/dev/null && echo "Link build/lib/python/PhysicsTools/NanoAODTools -> python created."
    fi
    if [ x${1} = 'xbuild' ]; then
	echo "Build directory ready, please source again standalone/env_standalone.sh without the build argument."
    else
	find build/lib/python python -type d \( -name 'condor*' -o -name '__pycache__' \) -prune -o -type d -execdir touch '{}/__init__.py' \;
	export NANOAODTOOLS_BASE=${PWD}
	export PYTHONPATH=${NANOAODTOOLS_BASE}/build/lib/python:${PYTHONPATH}
	echo "Standalone environment set."
    fi
    cd $CWD
else
    echo "Error in moving to the NanoAODTools directory to setup the standalone environment"
    cd $CWD
fi

