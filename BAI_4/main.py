from database import Base , engine, get_db
from fastapi import FastAPI , Depends , HTTPException
from sqlalchemy.orm import Session
from models import StudentModel
from services import get_all_students , delete_students_handler


app = FastAPI()
Base.metadata.create_all(bind = engine)

@app.get("/students")
def get_students(db : Session = Depends(get_db)):
    return get_all_students(db)

@app.delete("/students/{student_id}")
def delete_students(student_id:int,db : Session = Depends(get_db)):
    check_error = delete_students_handler(student_id=student_id , db=db)
    if check_error == 1:
        raise HTTPException(status_code= 404 , detail="Khoong tim thay hoc sinh can xoa")
    
    return {
        "message" : "Da xoa hoc sinh thanh cong",
        "data" : check_error
    } 
