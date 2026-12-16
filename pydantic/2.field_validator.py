from pydantic import BaseModel,EmailStr,Field,field_validator
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):

    name : str 
    age : int 
    gender : str
    email : EmailStr

    @field_validator('email')
    @classmethod
    def email_validator(cls,value):

        valid_email = ['hdfc.com','icici.com']

        domain_name = value.split('@')[-1]

        if domain_name not in valid_email:
            raise ValueError('Not correct Email')
        return value

patient = Patient(
    name='Ram',
    age = 20,
    gender='male',
    email='ram@gmail.com'
)

print(patient)