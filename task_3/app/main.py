import joblib
from fastapi import FastAPI

app = FastAPI()

model = joblib.load("tasks_model.joblib")

@app.post('/predict')
def predict_task(task: str):
    prediction = model.predict([task])
    return {"task": task, "priority": prediction[0]}