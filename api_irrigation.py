from pydantic import BaseModel
from fastapi import FastAPI
import uvicorn
import joblib

# Criar uma instância da API
app = FastAPI()

# Criar uma classe para validar o request body
class RequestBody(BaseModel):
    irrigation_hours: float

# Carregar o modelo
irrigation_model = joblib.load('irrigation_model.pkl')

@app.post('/predict')
def predict(data: RequestBody):
    # Preparar os dados para predição
    input_feature = [[data.irrigation_hours]]

    # Fazer a predição
    y_pred = irrigation_model.predict(input_feature)[0].astype(int)

    # Converter para lista
    return {'area_irrigated': y_pred.tolist()}
