"""PermitIntel MCP Server — Live US Building Permits, Contractor Licenses, Code Violations & Commercial CofOs."""
import os
import requests
try:
    from mcp.server.mcpserver import MCPServer as FastMCP
except ImportError:
    try:
        from mcp.server import MCPServer as FastMCP
    except ImportError:
        try:
            from mcp.server.fastmcp import FastMCP
        except ImportError:
            from fastmcp import FastMCP

mcp = FastMCP("PermitIntel-US-Construction-B2B")
APIFY_API = "https://api.apify.com/v2/acts"


def _run_actor(actor_slug: str, payload: dict) -> list[dict]:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        raise RuntimeError("Set APIFY_TOKEN environment variable to call PermitIntel endpoints.")
    url = f"{APIFY_API}/permit_intel~{actor_slug}/run-sync-get-dataset-items"
    r = requests.post(url, params={"token": token}, json=payload, timeout=150)
    r.raise_for_status()
    data = r.json()
    return data if isinstance(data, list) else []


@mcp.tool()
def get_360_construction_gtm_dossiers(metros: list[str] = ["miami_dade", "philadelphia", "austin"], limit_per_metro: int = 5) -> list[dict]:
    """Fetch 360-enriched US building permits with 12-state license verification, contractor websites/emails, and violation flags."""
    return _run_actor("us-construction-gtm-intelligence-pipeline", {"metros": metros, "limitPerMetro": limit_per_metro})


@mcp.tool()
def search_building_permits(metros: list[str] = ["miami_dade", "nyc", "los_angeles", "chicago"], trades: list[str] = [], limit_per_metro: int = 10) -> list[dict]:
    """Search real-time US municipal building permits across 30 metros with extracted equipment specs and 0-100 lead scores."""
    return _run_actor("us-building-permit-contractor-leads", {"metros": metros, "trades": trades, "limitPerMetro": limit_per_metro})


@mcp.tool()
def verify_contractor_licenses_and_emails(queries: list[str], registries: list[str] = ["FL", "CA", "TX", "NY_STATE", "AZ", "CT"]) -> list[dict]:
    """Verify US contractor state licenses, bonding, principals, corporate websites, and direct business emails across 12 jurisdictions."""
    return _run_actor("us-contractor-license-contact-enricher", {"queries": queries, "registries": registries, "limitPerQuery": 2})


@mcp.tool()
def search_code_violations_and_liens(metros: list[str] = ["philadelphia", "miami_dade_bldg", "nyc_ecb", "chicago"], limit_per_metro: int = 10) -> list[dict]:
    """Fetch open municipal code violations, unsafe structure citations, active liens, and property owners across 18 US feeds."""
    return _run_actor("us-code-violation-distressed-property-leads", {"metros": metros, "openOnly": True, "limitPerMetro": limit_per_metro})


@mcp.tool()
def search_commercial_cofo_business_openings(metros: list[str] = ["miami_dade_cu", "philadelphia_co", "seattle_bus", "chicago_bus"], limit_per_metro: int = 10) -> list[dict]:
    """Fetch newly issued US commercial Certificates of Occupancy (CofO), Certificates of Use, and brick-and-mortar business openings."""
    return _run_actor("us-commercial-certificate-of-occupancy-business-leads", {"metros": metros, "limitPerMetro": limit_per_metro})


@mcp.tool()
def search_solar_ev_battery_permits(metros: list[str] = ["san_diego", "los_angeles", "austin", "miami_dade"], limit_per_metro: int = 10) -> list[dict]:
    """Fetch US Solar PV, Tesla Powerwall/Enphase battery storage, EV charger, and 200A-400A panel upgrade permit leads."""
    return _run_actor("us-solar-ev-battery-permit-contractor-leads", {"metros": metros, "limitPerMetro": limit_per_metro})


@mcp.tool()
def search_roofing_and_storm_restoration_leads(permit_metros: list[str] = ["miami_dade", "dallas", "philadelphia"], limit_per_feed: int = 10) -> list[dict]:
    """Fetch US commercial/residential roofing permits (TPO, metal, tile, HVHZ) blended with open roof & exterior code violations."""
    return _run_actor("us-roofing-storm-restoration-contractor-leads", {"permitMetros": permit_metros, "limitPerFeed": limit_per_feed})


def main():
    mcp.run()

if __name__ == "__main__":
    main()
