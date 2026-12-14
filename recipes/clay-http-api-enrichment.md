# Clay.com 60-Second HTTP API Enrichment Setup (@permit_intel)

Turn any table of contractor names, permit addresses, or target metros in Clay into verified state licenses, bonding amounts, corporate websites, and direct business emails.

## 1. Enrich Existing Contractor Rows in Clay (HTTP API Column)
- **Method:** POST
- **Endpoint:** https://api.apify.com/v2/acts/permit_intel~us-contractor-license-contact-enricher/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN
- **Headers:** Content-Type: application/json
- **Body:**
```json
{
  "queries": [
    "{{Company Name}}"
  ],
  "registries": [
    "FL",
    "CA",
    "TX",
    "NY_STATE",
    "AZ",
    "WA"
  ],
  "limitPerQuery": 1,
  "discoverWebsitesAndEmails": true
}
```

## 2. Auto-Import Net-New Daily 360 Building Permit Leads into a Clay Webhook Table
Point the included n8n schedule (workflows/n8n-daily-360-construction-gtm.json) or an Apify Webhook at your Clay Table Webhook URL with monitorMode: true so you only enrich net-new permits issued in the last 24 hours.
