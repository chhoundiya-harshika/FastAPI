from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pymongo import MongoClient
from bson import ObjectId

class Student (BaseModel):
    name: str
    email: str
    course: str
class StudentUpdate(BaseModel):
    name : str | None = None 
    email : str | None = None 
    course : str | None = None 

#mongo connection
client = MongoClient("mongodb://localhost:27017/")

#selct database
db= client["student_db"]

#select collection
students_collection =db["student"]
app= FastAPI()

@app.get("/")
def home():
    return{
        "message":"hello everyone"
    }

@app.get("/health")
def health():
    try:
        client.admin.command("ping")
        return{
        "message":"mongodb connected successfully"
        }
    except Exception as e:
        return{
        "message":"mongo connection failed",
        "error":str(e)
    }

@app.post("/student", status_code=201)
def create_student(student: Student):
   
    result = students_collection.insert_one(
        {"name": student.name, "email": student.email, "course": student.course}
    )

    return {
        "message": "Student created successfully",
        "student_id": str(result.inserted_id),
    }
# @app.post("/student", status_code=201)
# def create_student(student: Student):
    # students_collection.insert_one(dict(student))

@app.get("/students")
def get_all_students():
    students_list = []

    for student in students_collection.find():
        students_list.append(
            {
                "id": str(student["_id"]),  # Convert ObjectId to string
                "name": student["name"],
                "email": student["email"],
                "course": student["course"],
            }
        )

    return students_list
