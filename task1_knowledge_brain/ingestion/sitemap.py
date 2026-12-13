from __future__ import annotations
import httpx
from bs4 import BeautifulSoup

SITEMAP_URL = "https://support.brilliantdirectories.com/support/sitemap.xml"

async def get_sitemap() -> list[str]:
    async with httpx.AsyncClient(timeout=30, follow_redirects=True) as client:
        response = await client.get(SITEMAP_URL)
        response.raise_for_status()
    soup = BeautifulSoup(response.text, "xml")
    return [node.get_text(strip=True) for node in soup.find_all("loc")]
