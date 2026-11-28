import pandas as pd

def compute_monthly_balance(df_gastos: pd.DataFrame, df_ingresos: pd.DataFrame) -> pd.DataFrame:
    """
    Agrupa por 'mes_periodo' / 'mes_correspondiente' y calcula:
    columnas ['mes', 'total_ingresos', 'total_gastos', 'balance_neto'].
    """
    raise NotImplementedError("Pendiente por implementar en analytics.py")

def compute_delinquency_by_unit(df_ingresos: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula por 'unidad': cuotas_esperadas, total_pagado, deuda_acumulada y tasa_morosidad_pct.
    Ordenado de mayor a menor deuda_acumulada.
    """
    raise NotImplementedError("Pendiente por implementar en analytics.py")

def summarize_expenses_by_category(df_gastos: pd.DataFrame) -> pd.DataFrame:
    """
    Agrupa por 'categoria' calculando: conteo_facturas, total_usd, promedio_usd, mediana_usd.
    """
    raise NotImplementedError("Pendiente por implementar en analytics.py")