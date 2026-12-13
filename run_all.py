
"""Launch all three local services."""
import subprocess
import sys
import time

commands = [
    [
        sys.executable, "-m", "uvicorn",
        "task1_knowledge_brain.app.main:app",
        "--host", "127.0.0.1", "--port", "8000"
    ],
    [
        sys.executable, "-m", "uvicorn",
        "task3_meeting_to_scope.app.main:app",
        "--host", "127.0.0.1", "--port", "8001"
    ],
    ["cmd", "/c", "npm", "run", "dev"],
]

processes = []

try:
    for command in commands:
        processes.append(subprocess.Popen(command))

    print("All services are starting...")
    print("Task 1: http://127.0.0.1:8000/docs")
    print("Task 2: http://127.0.0.1:3000/health")
    print("Task 3: http://127.0.0.1:8001/docs")

    while all(p.poll() is None for p in processes):
        time.sleep(1)

finally:
    for process in processes:
        if process.poll() is None:
            process.terminate()
