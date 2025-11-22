import os
import joblib
import numpy as np
import os

from src.contexts.api.models import PredictorRequest



class TrainModelController:
    def execute(self, request: PredictorRequest):
        print(request)
        # sex=request.sex.value
        # nuevo=request.nuevo
        x1=request.x1
        x2=request.x2
        x3=request.x3
       
        lr_model_path = os.getenv("MODELO_ENTRENADO")

        # Cargar el modelo desde el archivo
        modelo_cargado = joblib.load(lr_model_path)

        # Crear un nuevo dato para predecir (usar tres características: x1, x2, x3)
        # Esto construye un array de forma (1,3) esperado por un modelo entrenado con 3 features
        nuevo_dato = np.array([[x1, x2, x3]], dtype=int)

        # Verify model expects the same number of features (optional check)
        # n_features_expected = getattr(modelo_cargado, "n_features_in_", None)
        # if n_features_expected is not None and n_features_expected != nuevo_dato.shape[1]:
        #     msg = (
        #         f"Feature mismatch: model expects {n_features_expected} features, "
        #         f"but request provided {nuevo_dato.shape[1]}."
        #         " Retrain the model with the correct feature set or provide matching input."
        #     )
        #     print(msg)
        #     return {"status": "ERROR", "message": msg}

        # Hacer la predicción
        result = modelo_cargado.predict(nuevo_dato)

        # sklearn's predict returns a 1D array for single-target regressors
        pred_value = float(result[0])
        print(f"Predicción: {pred_value}")

        return {"status": "OK", "result": pred_value}

    
