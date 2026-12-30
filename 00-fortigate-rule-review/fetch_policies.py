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

response = requests.get(
    f"{FGT_URL}/api/v2/cmdb/firewall/policy", headers=headers, timeout=10)
response.raise_for_status()
data = response.json()

print(data)
