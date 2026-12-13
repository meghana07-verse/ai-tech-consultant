from __future__ import annotations
import asyncio, hashlib, json
from pathlib import Path
import httpx
from bs4 import BeautifulSoup

from task1_knowledge_brain.ingestion.sitemap import get_sitemap

DATA = Path(__file__).resolve().parents[1] / "data" / "articles"
DATA.mkdir(parents=True, exist_ok=True)

def extract_article(html: str, url: str) -> dict:
    soup = BeautifulSoup(html, "lxml")
    body = soup.select_one("article#article-body") or soup.select_one("main") or soup.body
    if body is None:
        raise ValueError("No readable article content found")
    images = []
    for img in body.select("img"):
        src = img.get("src") or img.get("data-src")
        if src:
            images.append({"url": str(httpx.URL(url).join(src)), "alt": img.get("alt", "")})
    for node in body.select("script, style, nav, footer"):
        node.decompose()
    title = (soup.title.get_text(" ", strip=True) if soup.title else "Untitled article")
    heading = body.find(["h1", "h2"])
    if heading:
        title = heading.get_text(" ", strip=True)
    return {"url": url, "title": title, "content": body.get_text(" ", strip=True), "images": images}

def save_article(article: dict) -> None:
    key = hashlib.sha256(article["url"].encode()).hexdigest()[:12]
    (DATA / f"{key}.json").write_text(json.dumps(article, indent=2, ensure_ascii=False), encoding="utf-8")

async def crawl(limit: int = 10, delay: float = 1.5) -> dict:
    urls = await get_sitemap()
    articles = [u for u in urls if "/support/solutions/articles/" in u][:limit]
    saved, failed = 0, []
    async with httpx.AsyncClient(timeout=30, follow_redirects=True, headers={"User-Agent": "AITechConsultantStudentProject/1.0"}) as client:
        for url in articles:
            try:
                response = await client.get(url); response.raise_for_status()
                save_article(extract_article(response.text, url)); saved += 1
            except (httpx.HTTPError, ValueError) as exc:
                failed.append({"url": url, "error": str(exc)})
            await asyncio.sleep(delay)
    (DATA.parent / "crawl_failures.json").write_text(json.dumps(failed, indent=2), encoding="utf-8")
    return {"found": len(articles), "saved": saved, "failed": len(failed)}

if __name__ == "__main__":
    print(asyncio.run(crawl()))
