from fastapi import FastAPI, HTTPException
import mysql.connector
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    email: str
    course: str
class StudentUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    course: str | None = None
    
def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="H@29_chho",
        database="student_db"
    )
    return connection

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Welcome to FastAPI"}

@app.get("/health")
def health_check():
    try:
        connection = get_connection()
        if connection.is_connected():
            connection.close()
            return {
                "status": "success",
                "message": "MySQL connected successfully"
            }
    except mysql.connector.Error as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

@app.post("/students", status_code=201)
def create_student(student: Student):
    connection = get_connection()
    cursor = connection.cursor()
    query = """
        INSERT INTO students (name, email, course)
        VALUES (%s, %s, %s)
    """
    values = (
        student.name,
        student.email,
        student.course
    )
    cursor.execute(query, values)
    connection.commit()
    student_id = cursor.lastrowid
    cursor.close()
    connection.close()
    return {
        "message": "Student created successfully",
        "student_id": student_id
    }

@app.get("/students")
def get_students():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    query = "SELECT * FROM students"
    cursor.execute(query)
    students = cursor.fetchall()

    cursor.close()
    connection.close()
    return {
        "Students": students
    }

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        UPDATE students 
        SET name = %s, email = %s, course = %s 
        WHERE id = %s
    """
    values = (
        student.name,
        student.email,
        student.course,
        student_id
    )
    cursor.execute(query, values)
    connection.commit()
    updated_rows = cursor.rowcount

    cursor.close()
    connection.close()

    if updated_rows == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    return {
        "message": "Student updated successfully"
    }

@app.get("/students/{student_id}")
def get_student(student_id: int):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    
    query = "SELECT * FROM students WHERE id = %s"
    
    cursor.execute(query, (student_id,))
    student = cursor.fetchone()

    cursor.close()
    connection.close()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
        UPDATE students
        SET name = %s, email = %s, course = %s
        WHERE id = %s
    """

    values = (
        student.name,
        student.email,
        student.course,
        student_id
    )

    cursor.execute(query, values)

    connection.commit()

    updated_rows = cursor.rowcount

    cursor.close()
    connection.close()

    if updated_rows == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student updated successfully"
    }
@app.patch("/students/{student_id}")
def patch_student(student_id: int, student: StudentUpdate):

    connection = get_connection()
    cursor = connection.cursor()

    
    cursor.execute(
        "SELECT * FROM students WHERE id = %s",
        (student_id,)
    )

    existing_student = cursor.fetchone()

    if existing_student is None:
        cursor.close()
        connection.close()

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    
    if student.name is not None:
        cursor.execute(
            "UPDATE students SET name = %s WHERE id = %s",
            (student.name, student_id)
        )

    
    if student.email is not None:
        cursor.execute(
            "UPDATE students SET email = %s WHERE id = %s",
            (student.email, student_id)
        )

    
    if student.course is not None:
        cursor.execute(
            "UPDATE students SET course = %s WHERE id = %s",
            (student.course, student_id)
        )

    connection.commit()

    cursor.close()
    connection.close()

    return {
        "message": "Student details updated successfully"
    }
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    query = "DELETE FROM students WHERE id = %s"

    cursor.execute(query, (student_id,))

    connection.commit()

    deleted_rows = cursor.rowcount

    cursor.close()
    connection.close()

    if deleted_rows == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully"
    }
    