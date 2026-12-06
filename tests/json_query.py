import requests
import json


indexTree_url = "https://xycertbsi.github.io/pygetos_source/"

reqIndex = requests.get(f"{indexTree_url}/index.json")



jsnIndex = json.loads(reqIndex.content)
lstIndex = list(jsnIndex["dists"])

requested_os = input("requested OS > ")
requested_arch = input("requested Arch: ")

reqOSi = 0
for i in lstIndex:
    if i == requested_os:
        reqOSi = 1
        print("OS in index found!")
        continue

if not reqOSi: print(f"Operating System not found: '{requested_os}'")  

reqFilename = {requested_os} + "_" + {requested_arch}.json

distRQ = requests.get(f"{indexTree_url}/sources/{reqFilename}")
jsDist = json.loads(distRQ.content)
findedDistUrl = jsDist["versions"].get(version)