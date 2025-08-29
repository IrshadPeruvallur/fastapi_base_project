from fastapi import FastAPI, HTTPException

from model import Student


app=FastAPI()

students: list[Student]=[
    Student(id=1,name="Irshad",school="Abc School",age=22)
]

@app.get("/")
def status()->dict:
    return {"status":"ok"}

@app.get("/students")
def get_student()->list[Student]:
    return students

@app.get("/students/{id}")
def get_single_student(id:int)->Student:
    for student in students:
        if student.id==id:
            return student
    raise HTTPException (status_code=404, detail=f"student with id:{id},not found ")

@app.post("/students")
def create_student(student:Student)->Student:
    for item in students:
        if item.id==student.id:
            raise HTTPException(status_code=400,detail=f"student with this id already exist")
    students.append(student)
    return student