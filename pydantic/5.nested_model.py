from pydantic import BaseModel,EmailStr,Field,field_validator
from typing import List,Dict,Optional,Annotated

class Address(BaseModel):

    city : str
    state : str
    pin : int

class Patient(BaseModel):

    name : str
    gender : str
    age : int
    address : Address

address1 = Address(
    city = "Pune",
    state = 'Maharashtra',
    pin= 431301
)

patient = Patient(
    name = "Ram",
    gender = 'Male',
    age = 40,
    address = address1
)

print(patient)