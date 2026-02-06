from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import subprocess
import sys
import os

app = FastAPI()

# Allow frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

mouse_process = None

@app.get("/")
def root():
    return {"status": "Backend running"}

@app.post("/mouse/start")
def start_mouse():
    global mouse_process

    if mouse_process is None:
        gesture_script = os.path.abspath(
            "../hand_gesture_project/main.py"
        )

        mouse_process = subprocess.Popen(
            [sys.executable, gesture_script]
        )

        return {"status": "Virtual mouse started"}

    return {"status": "Already running"}

@app.post("/mouse/stop")
def stop_mouse():
    global mouse_process

    if mouse_process:
        mouse_process.terminate()
        mouse_process = None
        return {"status": "Virtual mouse stopped"}

    return {"status": "Not running"}
