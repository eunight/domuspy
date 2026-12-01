import pandas as pd
import numpy as np

def Estadisticas(serie: pd.Series, iqr_multiplier: float = 1.5) -> list:
    q1=serie.quantile(0.25)
    q3=serie.quantile(0.75)
    iqr=q3-q1
    limite_superior=q3 + iqr_multiplier * iqr
    media=serie.mean()
    desviacion=serie.std()
    return [limite_superior,media,desviacion]

#Calcula Q1, Q3, IQR y limite_superior (Q3 + iqr_multiplier * IQR) por cada 'categoria'
#Retorna una tupla de dataframe
# el primer dataframe contiene todos los registros con columnas adicionales: 'limite_superior_usd', 'z_score' y 'es_anomalia'
# el segundo dataframe contiene solo los registros que son anomalías (es_anomalia == True 
def detect_category_anomalies(df_gastos: pd.DataFrame, iqr_multiplier: float = 1.5) -> tuple[pd.DataFrame, pd.DataFrame]:
    categorias= df_gastos["categoria"].unique()
    stats={}
    for categoria in categorias:
        stats[categoria] = Estadisticas(df_gastos[df_gastos['categoria'] == categoria]['monto_usd'], iqr_multiplier)

    df_tagged = df_gastos.copy()
    df_tagged['limite_superior_usd'] = df_tagged['categoria'].map(lambda x: stats[x][0])
    df_tagged['z_score'] = (df_tagged['monto_usd'] - df_tagged['categoria'].map(lambda x: stats[x][1])) / df_tagged['categoria'].map(lambda x: stats[x][2])
    df_tagged['es_anomalia'] = df_tagged['monto_usd'] > df_tagged['limite_superior_usd']

    df_anomalies = df_tagged[df_tagged['es_anomalia'] == True]

    return df_tagged, df_anomalies