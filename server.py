from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# GLOBAL variable to store progress
flash_progress = {"percent": 0}

# Allow the frontend to read this from anywhere
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/progress")
def get_progress():
    return flash_progress

@app.post("/progress/{percent}")
def update_progress(percent: int):
    global flash_progress
    flash_progress["percent"] = percent
    return {"status": "ok", "percent": percent}
