"""Start the Task 1 and Task 3 API. Start Task 2 separately with `npm run dev`."""
import uvicorn

if __name__ == "__main__":
    uvicorn.run("task1_knowledge_brain.app.main:app", host="127.0.0.1", port=8000, reload=False)
