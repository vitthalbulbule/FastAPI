from pydantic import BaseModel , Field , computed_field
from typing import List , Literal ,Annotated
import pickle
from fastapi import FastAPI
import pandas as pd


app = FastAPI()

with open('model.pkl','rb') as f:
    model = pickle.load(f)

class UserInpur(BaseModel):

    age : Annotated[int,Field(...,ge=0 , lt=120,description='Age of the User')]
    weight: Annotated[float,Field(...,gt=0 , lt=150,description='Weight of the User')]
    height : Annotated[float,Field(...,gt=0 , lt=150,description='Height of the User')]
    income_lpa : Annotated[float,Field(...,gt=0 ,description='Annual salary of the User')]
    smoker : Annotated[bool,Field(...,description='Smoker Yes or No')]
    city : Annotated[str,Field(...,description='The City where users belongs')]
    occupation : Annotated[Literal['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'],Field(description='Occupation of the User')]

