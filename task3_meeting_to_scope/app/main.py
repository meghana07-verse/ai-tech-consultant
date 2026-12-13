
from fastapi import FastAPI
from pydantic import BaseModel
from task3_meeting_to_scope.app.scope import (
    extract_requests,
    estimate,
    compare_scopes
)


app = FastAPI(title="Meeting to Scope")


class MeetingRequest(BaseModel):
    transcript: str


class ScopeUpdate(BaseModel):
    old_scope: list[str]
    new_scope: list[str]


@app.get("/")
def home():
    return {"message": "Meeting to Scope API is running"}


@app.post("/create-scope")
def create_scope(data: MeetingRequest):
    requests = extract_requests(data.transcript)

    results = []
    for request in requests:
        results.append({
            "requirement": request,
            "estimated_hours": estimate(request)
        })

    return {
        "requirements": results,
        "total_estimated_hours": sum(
            item["estimated_hours"] for item in results
        )
    }


@app.post("/compare-scope")
def update_scope(data: ScopeUpdate):
    return compare_scopes(data.old_scope, data.new_scope)
