from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
import mysql.connector



app=FastAPI()

#student class
class Student(BaseModel):
    name:str
    email:str
    course:str


@app.get("/")
def home():
    return{
        "message":"Welcome to Fast Api... . . ."
    }


@app.get("/health")
def checl_health():
    try:
        connection=get_db_connection()

        if connection.is_connected():
            connection.close()
            return{
                "status":"ok",
                "message":"health  check healthy....",
                "message":"MySQL connectd sucessfully"
            }
    except mysql.connector.Error as error:
        return{
            "status":"error",
            "message":str(error)
        }

def get_db_connection():
    connection=mysql.connector.connect(
        host="localhost",
        user="root",
        password="soham123",
        database="fastApi"
    )
    return connection

#insert new data using post method
@app.post("/students",status_code=201)
def create_student(student:Student):
    connection=get_db_connection()
    cursor=connection.cursor()

    query="""

        INSERT INTO students(name,email,course)
        VALUES(%s,%s,%s)
    """
    values=(

        student.name,
        student.email,
        student.course
    )
    cursor.execute(query,values)
    connection.commit()
    student_id=cursor.lastrowid

    cursor.close()
    connection.close()
    return{
        "message":"Student created sucessfully",
        "student_id":student_id
    }




