
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


# Pydantic Model
class JobCreate(BaseModel):

    company_name: str = Field(min_length=2)
    role: str = Field(min_length=2)
    status: str
    location: str


# Home endpoint
@app.get("/")
def home():
    return {"message": "Welcome to Job Application Tracker"}


# GET endpoint
@app.get("/jobs")
def get_jobs():
    return {"message": "Here you can see all job applications"}


# POST endpoint
@app.post("/jobs")
def add_job(job: JobCreate):

    return {
        "message": "Job application added successfully",
        "job_details": job
    }


# PUT endpoint
@app.put("/jobs/{job_id}")
def update_job(job_id: int):
    return {
        "message": "Job application updated successfully",
        "job_id": job_id
    }


# DELETE endpoint
@app.delete("/jobs/{job_id}")
def delete_job(job_id: int):
    return {
        "message": "Job application deleted successfully",
        "job_id": job_id
    }
