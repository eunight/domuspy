from pathlib import Path
import pandas as pd

def generate_audit_charts(
    df_balance: pd.DataFrame,
    df_gastos_tagged: pd.DataFrame,
    df_morosidad: pd.DataFrame,
    output_dir: Path
) -> list[Path]:
    """
    Genera y guarda en output_dir exactamente 3 gráficos PNG de alta resolución (dpi=150):
    1. balance_mensual.png (Ingresos vs. Egresos por mes)
    2. anomalias_categoria.png (Boxplot/dispersión por categoría destacando anomalías en rojo)
    3. ranking_morosidad.png (Barras horizontales de deuda acumulada por unidad)
    Retorna la lista de rutas Path generadas.
    """
    raise NotImplementedError("Pendiente por implementar en visualizer.py")