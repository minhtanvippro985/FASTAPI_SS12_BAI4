from pydantic import BaseModel

class StudentSchema(BaseModel):
    id: int 
    full_name:str 
    email:str