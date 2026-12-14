# Clay.com Zero-Middleware Setup for PermitIntel

1. In Clay, click **+ Create New -> Import data from Webhook** and copy your Clay Webhook URL.
2. Open **[US Construction GTM Intelligence Pipeline](https://apify.com/permit_intel/us-construction-gtm-intelligence-pipeline)** in Apify Console.
3. Paste your Clay Webhook URL into **`webhookUrl`**, check **`monitorMode: true`**, and save a **Daily 6:30 AM Schedule**.
4. Net-new verified contractors (with state license, bonding, official website, direct business email, phone, and extracted project specs) land automatically in your Clay table every morning.
