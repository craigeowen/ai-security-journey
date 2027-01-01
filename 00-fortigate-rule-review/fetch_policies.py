import requests
import os
import sys
from dotenv import load_dotenv

load_dotenv()

FGT_URL = os.getenv("FGT_URL")
FGT_TOKEN = os.getenv("FGT_TOKEN")

if not FGT_TOKEN or not FGT_URL:
    sys.exit("FGT_TOKEN or FGT_URL missing from .env")

def names(items):
    return ", ".join(item["name"] for item in items)

headers = {
    "Authorization": f"Bearer {FGT_TOKEN}",
    "Content-Type": "application/json",
}

response = requests.get(
    f"{FGT_URL}/api/v2/cmdb/firewall/policy", headers=headers, timeout=10)
response.raise_for_status()
data = response.json()

for policy in data["results"]:
    print(f"{policy['policyid']:^10} | {policy.get('name') or '(unnamed)':^30} | "
          f"{names(policy['srcintf']):^15} | {names(policy['srcaddr']):^15} -> "
          f"{names(policy['dstaddr']):^15} | {names(policy['dstintf']):^15} | {names(policy['service']):^20} | "
          f"{policy['status']:^10} | {policy['action']:^10} | {policy['logtraffic']:^10}")