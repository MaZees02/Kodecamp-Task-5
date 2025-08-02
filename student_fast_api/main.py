from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os

app = FastAPI()

DATA_FILE = "students.json"

# Load existing data or create an empty list

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

# Pydantic model for incoming requests
class SubjectScores(BaseModel):
    math: float
    english: float
    science: float

class Student(BaseModel):
    name: str
    subject_scores: SubjectScores

# Utility to calculate average and grade
def calculate_result(subject_scores):
    scores = list(subject_scores.values())
    average = sum(scores) / len(scores)
    if average >= 70:
        grade = 'A'
    elif average >= 60:
        grade = 'B'
    elif average >= 50:
        grade = 'C'
    elif average >= 40:
        grade = 'D'
    else:
        grade = 'F'
    return average, grade

# GET /students/
@app.get("/students/")
def get_all_students():
    try:
        return load_data()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

# GET /students/{name}
@app.get("/students/{name}")
def get_student(name: str):
    try:
        data = load_data()
        for student in data:
            if student["name"].lower() == name.lower():
                return student
        raise HTTPException(status_code=404, detail="Student not found.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

# POST /students/
@app.post("/students/")
def create_student(student: Student):
    try:
        data = load_data()
        for existing_student in data:
            if existing_student["name"].lower() == student.name.lower():
                raise HTTPException(status_code=400, detail="Student already exists.")
        average, grade = calculate_result(student.subject_scores.dict())
        student_record = {
            "name": student.name,
            "subject_scores": student.subject_scores.dict(),
            "average": average,
            "grade": grade
        }
        data.append(student_record)
        save_data(data)
        return student_record
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


