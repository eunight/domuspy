import pandas as pd

def validate_and_clean_expenses(df_gastos: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Valida formato de RIF (^[JVGPE]-\\d{8}-\\d$), montos > 0 y facturas duplicadas (rif + nro_factura).
    Retorna:
        df_clean: DataFrame con registros válidos listos para análisis.
        df_rejected: DataFrame con registros rechazados y columna 'motivo_rechazo'.
    """
    raise NotImplementedError("Pendiente por implementar en validator.py")

def validate_incomes(df_ingresos: pd.DataFrame) -> pd.DataFrame:
    """
    Verifica consistencia de columnas, tipos numéricos y estados ('Pagado', 'Parcial', 'Pendiente').
    Retorna el DataFrame limpio de ingresos.
    """
    raise NotImplementedError("Pendiente por implementar en validator.py")