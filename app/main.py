from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.modelo import PredictorTransporte

app = FastAPI(title="TravelTime API")

# CORS - permite que tu frontend llame al backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción cámbialo por tu dominio
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Endpoint de salud/prueba
@app.get("/")
async def root():
    return {"message": "TravelTime API is running", "status": "healthy"}

# Cargar el predictor (singleton)
predictor = PredictorTransporte()

class PredictionRequest(BaseModel):
    orig_lat: float
    orig_lon: float
    dest_lat: float
    dest_lon: float

@app.post("/predict")
async def predict_trip(data: PredictionRequest):
    try:
        # Llamada a tu modelo
        prediccion = predictor.predecir(
            data.orig_lon, 
            data.orig_lat,
            data.dest_lon, 
            data.dest_lat
        )
        
        minutos = float(prediccion[0])
        
        return {
            "success": True,
            "predicted_minutes": round(minutos, 1),
            "formatted_time": f"{round(minutos)} minutos"
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

# Para correr: uvicorn app.main:app --reload --port 8000
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
