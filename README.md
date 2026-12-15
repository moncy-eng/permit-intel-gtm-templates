# PermitIntel - US Building Permits, Contractor Licenses, Code Violations & Commercial CofO GTM Templates

<p align="center">
  <a href="https://apify.com/permit_intel/us-building-permit-contractor-leads"><img src="assets/icons/us-building-permit-contractor-leads.png" width="88" alt="us-building-permit-contractor-leads" /></a>
  <a href="https://apify.com/permit_intel/us-contractor-license-contact-enricher"><img src="assets/icons/us-contractor-license-contact-enricher.png" width="88" alt="us-contractor-license-contact-enricher" /></a>
  <a href="https://apify.com/permit_intel/us-code-violation-distressed-property-leads"><img src="assets/icons/us-code-violation-distressed-property-leads.png" width="88" alt="us-code-violation-distressed-property-leads" /></a>
  <a href="https://apify.com/permit_intel/us-commercial-certificate-of-occupancy-business-leads"><img src="assets/icons/us-commercial-certificate-of-occupancy-business-leads.png" width="88" alt="us-commercial-certificate-of-occupancy-business-leads" /></a>
  <a href="https://apify.com/permit_intel/us-construction-gtm-intelligence-pipeline"><img src="assets/icons/us-construction-gtm-intelligence-pipeline.png" width="88" alt="us-construction-gtm-intelligence-pipeline" /></a>
  <a href="https://apify.com/permit_intel/us-solar-ev-battery-permit-contractor-leads"><img src="assets/icons/us-solar-ev-battery-permit-contractor-leads.png" width="88" alt="us-solar-ev-battery-permit-contractor-leads" /></a>
  <a href="https://apify.com/permit_intel/us-roofing-storm-restoration-contractor-leads"><img src="assets/icons/us-roofing-storm-restoration-contractor-leads.png" width="88" alt="us-roofing-storm-restoration-contractor-leads" /></a>
</p>


[![moncy-eng/permit-intel-gtm-templates MCP server](https://glama.ai/mcp/servers/moncy-eng/permit-intel-gtm-templates/badges/score.svg)](https://glama.ai/mcp/servers/moncy-eng/permit-intel-gtm-templates) [![Listed on mcpservers.org](https://mcpservers.org/badge.svg)](https://mcpservers.org/servers/moncy-eng/permit-intel-gtm-templates) [![PyPI version](https://img.shields.io/pypi/v/permit-intel-mcp.svg)](https://pypi.org/project/permit-intel-mcp/)


Turnkey **Claude/Cursor MCP**, **Clay.com**, **n8n**, and **Python** B2B outbound automation templates powered by the 7 official [`@permit_intel`](https://apify.com/permit_intel) Apify Store Actors:

- **[`permit_intel/us-building-permit-contractor-leads`](https://apify.com/permit_intel/us-building-permit-contractor-leads)** - 30-Metro US Building Permit & Contractor Lead Feed
- **[`permit_intel/us-contractor-license-contact-enricher`](https://apify.com/permit_intel/us-contractor-license-contact-enricher)** - 12-State Contractor License, Website, Email & Bonding Enricher
- **[`permit_intel/us-code-violation-distressed-property-leads`](https://apify.com/permit_intel/us-code-violation-distressed-property-leads)** - 18-Feed Municipal Code Violations, Liens & Distressed Property Leads
- **[`permit_intel/us-commercial-certificate-of-occupancy-business-leads`](https://apify.com/permit_intel/us-commercial-certificate-of-occupancy-business-leads)** - 12-Metro Commercial Certificates of Occupancy (CofO) & New Business Leads
- **[`permit_intel/us-construction-gtm-intelligence-pipeline`](https://apify.com/permit_intel/us-construction-gtm-intelligence-pipeline)** - Flagship 360 Construction GTM Dossier Pipeline (Permits + Licenses + Emails + Violations)
- **[`permit_intel/us-solar-ev-battery-permit-contractor-leads`](https://apify.com/permit_intel/us-solar-ev-battery-permit-contractor-leads)** - 30-Metro Solar PV, EV Charger, Battery Storage & Panel Upgrade Leads
- **[`permit_intel/us-roofing-storm-restoration-contractor-leads`](https://apify.com/permit_intel/us-roofing-storm-restoration-contractor-leads)** - Roofing Permits, Storm Restoration & Open Exterior Code Violation Leads

## Included Templates
- `configs/claude_desktop_config.json` - Connect Claude Desktop, Cursor, or Windsurf directly to all 7 live US construction & property intelligence feeds.
- `n8n/daily_360_construction_gtm_workflow.json` - Importable n8n daily cron workflow running the 360 GTM Pipeline in `monitorMode`.
- `clay/clay_http_api_setup.md` - Copy-paste Clay Webhook & HTTP API enrichment recipe.
- `python/quickstart_360_pipeline.py` - 15-line Python SDK script.

## Try Online & Inspect Tools on Glama MCP Directory
You can browse `permit-intel-mcp`'s 7 tools, inspect its quality score, and test live queries in the browser using MCP Inspector on **[Glama MCP Servers](https://glama.ai/mcp/servers)** (`https://glama.ai/mcp/servers/@moncy-eng/permit-intel-gtm-templates`).

## Run Locally as a Python MCP Server (`uv` / `pip`)
```bash
pip install mcp requests
APIFY_TOKEN=your_token python permit_intel_mcp.py
```

## Zero-Install Hosted Remote MCP (Claude.ai, ChatGPT, Cursor & VS Code — OAuth / Streamable HTTP)
Connect directly in the cloud with **zero local Python or Docker install** via Apify's Streamable-HTTP MCP endpoint (supports 1-click browser OAuth or Bearer token):

**Hosted Remote MCP URL (All 7 `@permit_intel` Tools Pre-Loaded):**
```text
https://mcp.apify.com?tools=permit_intel/us-construction-gtm-intelligence-pipeline,permit_intel/us-building-permit-contractor-leads,permit_intel/us-contractor-license-contact-enricher,permit_intel/us-code-violation-distressed-property-leads,permit_intel/us-commercial-certificate-of-occupancy-business-leads,permit_intel/us-solar-ev-battery-permit-contractor-leads,permit_intel/us-roofing-storm-restoration-contractor-leads
```

**Cursor / VS Code / Claude Remote JSON Config (Bearer Token Option):**
```json
{
  "mcpServers": {
    "permit-intel-cloud": {
      "url": "https://mcp.apify.com?tools=permit_intel/us-construction-gtm-intelligence-pipeline,permit_intel/us-building-permit-contractor-leads,permit_intel/us-contractor-license-contact-enricher,permit_intel/us-code-violation-distressed-property-leads,permit_intel/us-commercial-certificate-of-occupancy-business-leads,permit_intel/us-solar-ev-battery-permit-contractor-leads,permit_intel/us-roofing-storm-restoration-contractor-leads",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```


## Zero-Clone Local Install via PyPI (`uvx` / `pipx`)
Run locally in Claude Desktop, Cursor, or Windsurf without cloning the repo:
```json
{
  "mcpServers": {
    "permit-intel": {
      "command": "uvx",
      "args": [
        "permit-intel-mcp"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

<!-- mcp-name: io.github.moncy-eng/permit-intel-mcp -->
