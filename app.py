
from fastapi import FastAPI

app = FastAPI(title="Task Tracker API")

tasks = []

@app.get("/")
def home():
    return {"message": "Task Tracker API is running"}

@app.get("/tasks")
def get_tasks():
    return tasks
@app.get("/tasks/filter")
def filter_tasks():
    return {"message": "Task filter feature"}