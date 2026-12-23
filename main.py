from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {
    "project": "TaskFlow",
    "message": "Welcome to TaskFlow API"
}