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


if __name__ == "__main__":
  import matplotlib.pyplot as plt

  # 1. Datos de prueba (con un par de gastos locos obvios: 450 y 800)
  datos_prueba = {
      "categoria": [
          "Electricidad",
          "Electricidad",
          "Electricidad",
          "Electricidad",
          "Electricidad",
          "Electricidad",
          "Ascensores",
          "Ascensores",
          "Ascensores",
          "Ascensores",
          "Ascensores",
          "Ascensores",
      ],
      "monto_usd": [
          45,
          50,
          48,
          52,
          49,
          450,  # 450 es anomalía
          100,
          110,
          105,
          115,
          108,
          800,  # 800 es anomalía
      ],
  }
  df_prueba = pd.DataFrame(datos_prueba)

  df_etiquetado, df_anomalias = detect_category_anomalies(df_prueba)

  print("--- TABLA COMPLETA ---")
  print(df_etiquetado)
  print("\n--- SOLO ANOMALÍAS DETECTADAS ---")
  print(df_anomalias)
  normales = df_etiquetado[df_etiquetado["es_anomalia"] == False]
  anomalas = df_etiquetado[df_etiquetado["es_anomalia"] == True]

  plt.scatter(
      normales["categoria"], normales["monto_usd"], color="blue", label="Normal"
  )
  plt.scatter(
      anomalas["categoria"],
      anomalas["monto_usd"],
      color="red",
      s=100,
      label="Anomalía",
  )

  plt.title("Prueba de detección de anomalías")
  plt.ylabel("Monto (USD)")
  plt.legend()
  plt.show()