import os, requests

TOKEN = os.environ["APIFY_TOKEN"]
URL = "https://api.apify.com/v2/acts/permit_intel~us-construction-gtm-intelligence-pipeline/run-sync-get-dataset-items"
resp = requests.post(
    URL,
    params={"token": TOKEN},
    json={"metros": ["miami_dade", "philadelphia", "austin"], "limitPerMetro": 5},
    timeout=120,
)
for lead in resp.json():
    print(lead["gtm_score"], lead["metro"], lead["contractor_name"], lead["contractor_phone"], lead["contractor_email"], lead["contractor_website"])
