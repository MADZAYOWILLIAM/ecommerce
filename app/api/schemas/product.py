from debian import timestamp
from google.auth import default

from app.api.schemas import customer
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

from uuid import UUID



class ProductBase(BaseModel):
    name:str
    description:str
    price:float=Field(default=0.0)
    image:str

class ProductCreate(ProductBase):
    customer_email:EmailStr
    customer_phone:int | None= Field(default=None)


class ProductRead(ProductBase):
    id:UUID
    created_at:datetime
    updated_at:datetime
    customer:customer.CustomerRead

    

class ProductUpdate(BaseModel):
    name:str | None = None
    description:str | None = None
    price:float | None = None
    image:str | None = None
    timestamp:datetime | None =Field(default=None)