import requests
import sys
import subprocess
import json


# check the distro is exists if its requested
def checkExists(name, arch, version):
    # exists in the index check

    reqIndex = requests.get("https://xycertbsi.github.io/pytheOS/index.json")
    jsIndex = json.loads(reqIndex.content);

    neededName = f"{name}_{arch}"
    jsIndex_dists_list = list(jsIndex["dists"])

    existsIndex = 0
    for i in jsIndex_dists_list:
        if i == neededName:
            existsIndex = 1
            continue

    # if not exists quit right now.
    if existsIndex == 0: return 0 

    # version check

    neededName_f = f"{name}_{arch}.json"

    reqDist = requests.get(f"https://xycertbsi.github.io/pytheOS/{neededName_f}")
    if reqDist.status_code == 404: print(f"OPEN TICKET - WRONG NAME FOR THE FILE BY INDEX: {neededName_f}"); sys.exit(1)

    jsDist = json.loads(reqDist.content)
    jsDist_version_list = list(jsDist["versions"])

    existsDist = 0
    for i in jsDist_version_list:
        if i == version:
            existsDist = 1
            continue

    return existsDist

# get data
def getUrl(name, arch, version):
    fname = f"{name}_{arch}.json"
    distRQ = requests.get(f"https://xycertbsi.github.io/pytheOS/{fname}")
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
    if output_name is None:
        subprocess.run(["wget", f"{down_url}"])
    else:
        subprocess.run(["wget", f"{down_url}", "-O", f"{output_name}"])

# main process
def main_init():
    name, version, arch, output_name = argParser()

    if checkExists(name, arch, version):
        print(f"~ '{name}' - '{version}' on '{arch}' is found!")
    else:
        print(f"~ '{name}' - '{version}' on '{arch}' is not exists!")
        sys.exit(1)

    wgetDownload(getUrl(name, arch, version), output_name)

if __name__ == "__main__":
    main_init()