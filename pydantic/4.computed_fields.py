from pydantic import BaseModel,EmailStr,Field,field_validator,model_validator,computed_field
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):

    name : str 
    age : int 
    gender : str
    # email : EmailStr
    weight : float
    height : float

    @computed_field
    def bmi(self)->float:

        bmi=round(self.weight/(self.height**2),2)
        return bmi

patient = Patient(name='Ram',
                  age = 50,
                  gender = 'Male',
                  weight = 55,
                  height=1.5)

print(patient)
print(patient.bmi)