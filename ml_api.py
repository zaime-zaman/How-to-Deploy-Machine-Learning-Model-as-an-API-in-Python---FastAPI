from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import json 

app = FastAPI()

# making the class for input data
class model_input(BaseModel):
    Pregrancies: int
    Glucose: int
    BloodPressure: int
    SkinThickness: int
    Insulin: int
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int


# loading the model

model = pickle.load(open("ml model/diabetes_model.sav", "rb"))


@app.post('/predict')
def predict_diabetes(data: model_input):
    

    input_data = data.json()

    input_dict = json.loads(input_data)
    input_list = [input_dict['Pregrancies'], input_dict['Glucose'], input_dict['BloodPressure'],
                  input_dict['SkinThickness'], input_dict['Insulin'], input_dict['BMI'],
                  input_dict['DiabetesPedigreeFunction'], input_dict['Age']]
    prediction = model.predict([input_list])
    if (prediction[0] == 0):
        return {'result': 'The person is not diabetic'}
    else:
        return {'result': 'The person is diabetic'}

