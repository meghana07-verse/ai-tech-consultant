from __future__ import annotations
import json, re
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "articles"
STOP = {"what", "how", "the", "and", "for", "can", "you", "does", "with", "from", "this", "that", "are", "is", "a", "to", "in", "of", "my", "i"}

def terms(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) > 2 and w not in STOP}

def search_articles(question: str, limit: int = 3) -> list[dict]:
    query = terms(question)
    scored=[]
    for path in DATA.glob("*.json"):
        try: article=json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError): continue
        content = article.get("title", "") + " " + article.get("content", "")
        words=terms(content); score=len(query & words)
        if score: scored.append((score, article))
    scored.sort(key=lambda x:x[0], reverse=True)
    return [a for _,a in scored[:limit]]
