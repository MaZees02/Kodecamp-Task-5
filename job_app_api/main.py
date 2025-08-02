# main.py
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
import file_handler

app = FastAPI()

# Model for a job application
class JobApplication(BaseModel):
    name: str
    company: str
    position: str
    status: str  # e.g., pending, accepted, rejected

# POST /applications/
@app.post("/applications/")
def add_application(application: JobApplication):
    try:
        data = file_handler.load_applications()
        data.append(application.dict())
        file_handler.save_applications(data)
        return {"message": "Application added successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# GET /applications/
@app.get("/applications/")
def get_all_applications():
    try:
        return file_handler.load_applications()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# GET /applications/search?status=pending
@app.get("/applications/search")
def search_by_status(status: str = Query(...)):
    try:
        data = file_handler.load_applications()
        result = [app for app in data if app["status"].lower() == status.lower()]
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
