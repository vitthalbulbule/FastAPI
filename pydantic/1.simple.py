from pydantic import BaseModel,EmailStr,Field
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):

    name : str = Field(max_length=15)
    age : int = Field(gt=0,lt=100)
    Gender : str
    email : Annotated[EmailStr,Field(description="Give the proper mail of the user")]

patient = Patient(name='Ram',age=10,Gender='Male')

print(patient)