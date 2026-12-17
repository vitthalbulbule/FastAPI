from fastapi import FastAPI , Path ,HTTPException ,Query
import json
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field,computed_field
from typing import List,Annotated,Literal


app = FastAPI()

class Patient(BaseModel):

    id : Annotated[str,Field(...,description='Patient Id , Ex (P001)')]
    name : Annotated[str,Field(...,description='Name of the patient')]
    city : str
    age : Annotated[int,Field(gt=0,le=100)]
    gender : Annotated[Literal['male', 'female', 'others'], Field(..., description='Gender of the patient')]
    height: Annotated[float, Field(..., gt=0, description='Height of the patient in mtrs')]
    weight: Annotated[float, Field(..., gt=0, description='Weight of the patient in kgs')]

    @computed_field
    @property
    def bmi(self)->float:
        bmi = self.weight/(self.height**2)
        return bmi

    @computed_field
    @property
    def verdict(self)->str:
        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi < 25:
            return 'Normal'
        elif self.bmi < 30:
            return 'Normal'
        else:
            return 'Obese'

def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)
    return data


def save_data(data):
    with open('patients.json', 'w') as f:
        json.dump(data, f)


@app.get('/')
def hello():
    return {'message ': 'PATIENT RECORD MANAGEMENT' }


@app.get('/about')       # Endpoint for the about
def about():
    return {'message':"A fully system that gives the options to manage the patient record through the API"}


@app.get('/view')         # Endpoint for view the data
def view():

    data = load_data()

    return data


# Viewing The data using the path parameter 

@app.get('/patient/{patient_id}')                          # Path Parameter
def view_patient(patient_id : str = Path(... , description='Patient Id in the Database',example='P001')):

    data = load_data()

    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404,detail = 'Patient not found')


# Sorting the data using the Query Parameter
@app.get('/sort')
def sort_patients(sort_by : str = Query(...,description='Sort on the basic of Weight , Height and BMI'),order : str = Query(description='Order the data in between asc and desc')):

    valid_sort =['height','weight','bmi']

    if sort_by not in valid_sort:
        raise HTTPException(status_code=400,detail = 'Provided field is invalid , selcet field from {valid_sort}')

    if order not in ['asc','desc']:
        raise HTTPException(status_code=400 , detail='Invalid order select between asc and desc')

    data = load_data()

    sort_order = True if order=='desc' else False
    sorted_data = sorted(data.values() , key = lambda x:x.get(sort_by,0),reverse=sort_order)

    return sorted_data


# POST METHOD

@app.post('/create')
def create_patient(patient: Patient):

    # load existing data
    data = load_data()

    # check if the patient already exists
    if patient.id in data:
        raise HTTPException(status_code=400, detail='Patient already exists')

    # new patient add to the database
    data[patient.id] = patient.model_dump(exclude=['id'])

    # save into the json file
    save_data(data)

    return JSONResponse(status_code=201, content={'message':'patient created successfully'})