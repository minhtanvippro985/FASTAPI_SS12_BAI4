from models import StudentModel
from sqlalchemy.orm import Session
from schemas import StudentSchema

def get_all_students(db):
    return db.query(StudentModel).all()

def delete_students_handler(db:Session , student_id):
    found_student = db.query(StudentModel).filter(StudentModel.id == student_id).first()
    if found_student is None:
        return 1 
    
    db.delete(found_student)
    db.commit()
    db.refresh(found_student)
    return found_student
