from fastapi import FastAPI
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