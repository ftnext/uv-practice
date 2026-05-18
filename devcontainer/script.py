# /// script
# dependencies = [
#   "requests<3",
#   "rich",
# ]
# ///

import csv

import requests
from rich.pretty import pprint

resp = requests.get("https://peps.python.org/api/peps.json")
data = resp.json()
peps = [(k, v["title"]) for k, v in data.items()]
pprint(peps[:10])

with open("peps.csv", "w") as f:
    writer = csv.writer(f)
    writer.writerows(peps)
