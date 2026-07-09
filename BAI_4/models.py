from sqlalchemy import Column ,Integer , String 
from database import Base

class StudentModel(Base):
    __tablename__ = "student_table"
    id = Column(Integer , autoincrement= True , nullable= False , primary_key= True)
    full_name = Column(String(255) , nullable= False)
    email = Column(String(255) , nullable= False , unique= True)

