import requests
import sys
import subprocess
import json

indexTree_url = "https://xycertbsi.github.io/pygetos_source"

# check the distro is exists if its requested
def checkExists(name, arch, version):

    # checking the operating System exists in the INDEX
    reqIndex = requests.get(f"{indexTree_url}/index.json")
    jsIndex = json.loads(reqIndex.content)
    distsList = list(jsIndex["dists"])
    reqDistI = 0
    for i in distsList:
        if i == name:
            reqDistI = 1
            continue
    if reqDistI == 0: print(f"Operating System not exists: '{name}'"); sys.exit(1)

    # checking the operating System with the architecure exists
    req_fname = f"{name}_{arch}.json"
    reqArch = requests.get(f"{indexTree_url}/sources/{req_fname}")
    if reqArch.status_code == 404:
        print(f"Operating System '{name}' not exists with architecure: '{arch}'")
        sys.exit(1)

    # checking the version is exists
    reqVer = requests.get(f"{indexTree_url}/sources/{req_fname}")
    jsDist = json.loads(reqVer.content)
    findedDistUrl = list(jsDist["versions"])
    for i in findedDistUrl:
        if i == version:
            return 1
        
    print(f"Operating system: '{name}' on '{arch}' of version: '{version}' not exists!")
    return 0

# get data
def getUrl(name, arch, version):
    fname = f"{name}_{arch}.json"
    distRQ = requests.get(f"{indexTree_url}/sources/{fname}")
    jsDist = json.loads(distRQ.content)
    findedDistUrl = jsDist["versions"].get(version)
    return findedDistUrl

# help source
def phelp():
    print(f"Usage: {sys.argv[0]} <name> <version> <arch> [--output <name>]")
    sys.exit(1)

# argument parser
#   0       1        2       3        4        5
# main.py <name> <version> <arch> [--output <name>]
def argParser():
    # create def global vars(i think)
    name = None
    version = None
    arch = None
    output_name = None

    # create a counter how many args are provided
    argc = len(sys.argv)
    
    # if just 3 arg is ok
    if argc == 4:
        name    = sys.argv[1]
        version = sys.argv[2]
        arch    = sys.argv[3]
    
    # if more than 4 arg is passed: 
    elif argc >= 5:
        # if 4 is '--output' or not
        if sys.argv[4] == "--output":
            if argc == 6:
                output_name = sys.argv[5]
            else:
                print("[--output] Provide name!")
                phelp()
    
        # unknown argument for the 4th arg case
        else:
            print(f"Unknown argument: '{sys.argv[4]}'")
            phelp()
    
        name    = sys.argv[1]
        version = sys.argv[2]
        arch    = sys.argv[3]
    
    else:
        phelp()

    return name, version, arch, output_name

# the downloader
def wgetDownload(down_url, output_name):
    if requests.get(down_url).status_code == 404:
        print("The download URL got: 404 please open issue on pygetOS")
        sys.exit(1)
        
    if output_name is None:
        subprocess.run(["wget", f"{down_url}"])
    else:
        subprocess.run(["wget", f"{down_url}", "-O", f"{output_name}"])

# main process
def main_init():
    name, version, arch, output_name = argParser()

    if checkExists(name, arch, version):
        print(f"Operating system: '{name}' on '{arch}' of version: '{version}' found!")
    else:
        sys.exit(1)

    wgetDownload(getUrl(name, arch, version), output_name)

if __name__ == "__main__":
    main_init()