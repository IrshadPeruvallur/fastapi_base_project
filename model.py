from pydantic import BaseModel


class Student(BaseModel):
    id:int
    name:str
    school:str
    age:int