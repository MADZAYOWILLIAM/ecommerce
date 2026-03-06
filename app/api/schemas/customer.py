from os import name

from pydantic import BaseModel, EmailStr


class CustomerBase(BaseModel):
    name:str
    email:EmailStr

class CustomerCreate(CustomerBase):
    password:str
 

class CustomeerRead(CustomerBase):
    pass

    