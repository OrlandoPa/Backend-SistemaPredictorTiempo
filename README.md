# TravelTime - Backend API

Este repositorio contiene la API del backend para **TravelTime**, un sistema de predicción inteligente de tiempos de viaje para transporte privado en Trujillo, Perú.

El backend utiliza **FastAPI** para exponer los servicios web y un modelo de aprendizaje automático basado en **LightGBM** entrenado con variables espaciales (coordenadas de origen y destino) y temporales (hora, día de la semana, mes).

## 📂 Estructura del Repositorio
```
Backend/
├── app/
│   ├── __init__.py
│   ├── main.py                # Servidor FastAPI y endpoints
│   ├── modelo.py              # Clase PredictorTransporte (LightGBM) y preprocesamiento
│   └── modelo_lightgbm.txt    # Archivo del modelo LightGBM entrenado
├── data/
│   ├── X_test.csv             # Set de prueba (características)
│   └── y_test.csv             # Set de prueba (etiquetas reales)
├── tests/
│   ├── __init__.py
│   └── test.py                # Script de prueba local de predicción y métricas (MAE, RMSE, R²)
├── .gitignore                 # Reglas de exclusión para Python/Virtualenvs
├── requirements.txt           # Dependencias de Python requeridas
└── README.md                  # Este documento descriptivo
```

## 🛠️ Requisitos e Instalación

### 1. Clonar o acceder al repositorio
Asegúrate de estar en el directorio raíz del backend:
```bash
cd "C:\Users\lalop\Downloads\Backend Sistema PredictorTiempo"
```

### 2. Crear y activar un entorno virtual (Recomendado)
*   **Windows (PowerShell)**:
    ```powershell
    python -m venv .venv
    .venv\Scripts\Activate.ps1
    ```
*   **macOS / Linux**:
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

### 3. Instalar las dependencias
```bash
pip install -r requirements.txt
```

---

## 🚀 Ejecución del Servidor local

Para levantar la API localmente en modo desarrollo con recarga automática:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
La API estará disponible en `http://localhost:8000` y la documentación interactiva autogenerada en `http://localhost:8000/docs`.

---

## 🧪 Pruebas y Evaluación del Modelo

Puedes validar que el modelo de LightGBM carga de forma correcta y corre sus métricas de precisión ejecutando el script de test:
```bash
python tests/test.py
```
Este script imprimirá en consola las estadísticas de desempeño del modelo:
- **MAE** (Error promedio absoluto)
- **RMSE** (Raíz del error cuadrático medio)
- **R²** (Coeficiente de determinación)
- Una predicción de prueba para verificar que la inferencia funciona.

---

## 🔌 API Endpoints

### `POST /predict`
Predice el tiempo de viaje estimado (en minutos) entre un origen y un destino.

*   **URL**: `/predict`
*   **Método**: `POST`
*   **Cabeceras**: `Content-Type: application/json`
*   **Cuerpo de la petición (JSON)**:
    ```json
    {
      "orig_lat": -8.112048,
      "orig_lon": -79.009382,
      "dest_lat": -8.126904,
      "dest_lon": -79.031437
    }
    ```
*   **Respuesta de éxito (JSON)**:
    ```json
    {
      "success": true,
      "predicted_minutes": 12.4,
      "formatted_time": "12 minutos"
    }
    ```
