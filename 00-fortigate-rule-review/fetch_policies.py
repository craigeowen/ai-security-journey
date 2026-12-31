import requests
import os
import sys
import json
from dotenv import load_dotenv

load_dotenv()

FGT_URL = os.getenv("FGT_URL")
FGT_TOKEN = os.getenv("FGT_TOKEN")

if not FGT_TOKEN or not FGT_URL:
    sys.exit("FGT_TOKEN or FGT_URL missing from .env")


headers = {
    "Authorization": f"Bearer {FGT_TOKEN}",
    "Content-Type": "application/json",
}

response = requests.get(
    f"{FGT_URL}/api/v2/cmdb/firewall/policy", headers=headers, timeout=10)
response.raise_for_status()
data = response.json()

data_results = data['results'][0]

for key in data['results']:
    srcintf_list = key['srcintf']
    srcintf_dict = srcintf_list[0]
    dstintf_list = key['dstintf']
    dstintf_dict = dstintf_list[0]
    outer_service_list = key['service']
    inner_service_list = []
    service_list = ''
    for k in outer_service_list:
        inner_service_list.append(k['name'])
        for i in inner_service_list:
            service_list = ' '.join(inner_service_list)

    print(f"""{key['policyid']} | {key['name']} | {key['action']} | {srcintf_dict['name']} -> {dstintf_dict['name']} | {service_list} | log: {key['logtraffic']}""")





