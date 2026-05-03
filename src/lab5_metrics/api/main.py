import os
from fastapi import FastAPI, UploadFile
import shutil
from lab5_metrics.services.metrics_service import analizar

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

@app.post("/analyze-metrics")
def analyze(file: UploadFile):

    os.makedirs(DATA_DIR, exist_ok=True)
    
    file_path = os.path.join(DATA_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

        result = analizar(file_path)

        return result