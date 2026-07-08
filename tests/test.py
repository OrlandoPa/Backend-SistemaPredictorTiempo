import sys
import os

# Add parent directory (backend root) to sys.path to allow absolute imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.modelo import PredictorTransporte

predictor = PredictorTransporte()
predictor.evaluar()

# Coordenadas de prueba (Trujillo)
longitud_inicio = -79.00938224159114	
latitud_inicio = -8.1120489904498
longitud_fin = -79.03143759194869	
latitud_fin = -8.126904992116339

distancia = predictor._haversine(latitud_inicio, longitud_inicio, latitud_fin, longitud_fin)
hora = 7
dia = 0
mes = 4
prediccion = predictor._predecir_test(longitud_inicio, latitud_inicio, longitud_fin, latitud_fin, distancia, hora, dia, mes)
print(f"Distancia calculada: {distancia} km")
print(f"Predicción (test): {prediccion}")
prediccion2 = predictor.predecir(longitud_inicio, latitud_inicio, longitud_fin, latitud_fin)
print(f"Predicción completa (predecir): {prediccion2}")
