from pydantic import BaseModel,EmailStr,Field,field_validator,model_validator
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):

    name : str 
    age : int 
    gender : str
    # email : EmailStr
    contact = Dict[str,str]

    # @field_validator('email')
    # @classmethod
    # def email_validator(cls,value):

    #     valid_email = ['hdfc.com','icici.com']

    #     domain_name = value.split('@')[-1]

    #     if domain_name not in valid_email:
    #         raise ValueError('Not correct Email')
    #     return value

    @model_validator(mode='after')
    def validate_emergency_contact(cls,model):

        if model.age > 60 and 'emergency' not in model.contact:
            raise ValueError('If the age is grater than 60 , its must requires an emenrgency number')
        return model
patient = Patient(
    name='Ram',
    age = 20,
    gender='male',
    # email='ram@gmail.com',
    contact={'emergency':'123456'}
)

print(patient)