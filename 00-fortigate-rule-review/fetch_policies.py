import requests
import os
import sys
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

def names(items):
    return ", ".join(item["name"] for item in items)

def get_policies():
    response = requests.get(
        f"{FGT_URL}/api/v2/cmdb/firewall/policy", headers=headers, timeout=10)
    response.raise_for_status()
    data = response.json()
    policies = []
    for policy in data["results"]:
        policies.append({
            "id": policy["policyid"],
            "name": policy.get("name") or "(unnamed)",
            "srcintf": names(policy["srcintf"]),
            "srcaddr": names(policy["srcaddr"]),
            "dstintf": names(policy["dstintf"]),
            "dstaddr": names(policy["dstaddr"]),
            "service": names(policy["service"]),
            "status": policy["status"],
            "action": policy["action"],
            "logging": policy["logtraffic"]
        })
    return policies

if __name__ == "__main__":
    policies = get_policies()
    for policy in policies:
        print(f"{policy['id']:^10} | {policy['name']:^30} | "
              f"{policy['srcintf']:^15} | {policy['srcaddr']:^15} -> "
              f"{policy['dstaddr']:^15} | {policy['dstintf']:^15} | {policy['service']:^20} | "
              f"{policy['status']:^10} | {policy['action']:^10} | {policy['logging']:^10}")