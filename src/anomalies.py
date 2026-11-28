import pandas as pd
import numpy as np

def detect_category_anomalies(df_gastos: pd.DataFrame, iqr_multiplier: float = 1.5) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Calcula Q1, Q3, IQR y limite_superior (Q3 + iqr_multiplier * IQR) por cada 'categoria' usando NumPy.
    Retorna:
        df_tagged: df_gastos con columnas nuevas ['limite_superior_usd', 'z_score', 'es_anomalia'].
        df_anomalies: subconjunto filtrado donde es_anomalia == True.
    """
    raise NotImplementedError("Pendiente por implementar en anomalies.py")