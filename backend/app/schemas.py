from pydantic import BaseModel

class StudentCreate(BaseModel):
    first_name: str
    last_name: str
    email: str
    password: str

class StudentOut(BaseModel):
    student_id: int
    first_name: str
    last_name: str
    email: str

    class Config:
        orm_mode = True



