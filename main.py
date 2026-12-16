from fastapi import FastAPI , Path ,HTTPException ,Query
import json

app = FastAPI()

def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)
    return data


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