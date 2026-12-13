from __future__ import annotations
import json
from pathlib import Path
from fastapi import FastAPI
from pydantic import BaseModel, Field
from task1_knowledge_brain.retrieval.search import search_articles
from task1_knowledge_brain.ingestion.crawler import crawl

app=FastAPI(title="AI Tech Consultant - Knowledge Brain", version="1.0.0")
FEEDBACK=Path(__file__).resolve().parents[1]/"data"/"feedback"
FEEDBACK.mkdir(parents=True, exist_ok=True)
class Question(BaseModel): question: str = Field(min_length=3, max_length=2000)
class ExpertAnswer(BaseModel): question: str; answer: str; expert: str = "Human expert"

@app.get("/")
async def home(): return {"service":"Knowledge Brain", "status":"running"}
@app.get("/health")
async def health(): return {"status":"healthy"}
@app.post("/ask")
async def ask(payload: Question):
    matches=search_articles(payload.question)
    if not matches:
        ticket={"question":payload.question,"status":"open"}
        path=FEEDBACK/"escalations.json"
        old=json.loads(path.read_text()) if path.exists() else []
        old.append(ticket); path.write_text(json.dumps(old,indent=2),encoding="utf-8")
        return {"answer":"I could not find a reliable answer in the indexed help articles. This question has been sent for human review.","sources":[],"escalated":True}
    snippets=[]
    for a in matches:
        snippets.append({"title":a.get("title"),"url":a.get("url"),"excerpt":a.get("content","")[:900]})
    # Transparent baseline: source-grounded extractive answer, not a claim of Claude generation.
    answer="I found these relevant help-centre articles. Review the cited pages for the full steps: " + " ".join(x["title"] for x in snippets)
    return {"answer":answer,"sources":[{"title":x["title"],"url":x["url"]} for x in snippets],"evidence":snippets,"escalated":False}
@app.post("/crawl")
async def run_crawl(limit:int=10): return await crawl(limit= max(1,min(limit,50)))
@app.post("/expert-answer")
async def expert_answer(payload: ExpertAnswer):
    path=FEEDBACK/"expert_answers.json"; rows=json.loads(path.read_text()) if path.exists() else []
    rows.append(payload.model_dump()); path.write_text(json.dumps(rows,indent=2),encoding="utf-8")
    return {"saved":True,"message":"Expert answer stored for review. Add it to the knowledge articles before relying on it in responses."}
