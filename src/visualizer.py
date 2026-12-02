"""Generación de gráficos para los reportes de auditoría."""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


def plot_balance_mensual(df_balance: pd.DataFrame, output_path: Path) -> None:
    """Genera y guarda el gráfico del balance y los totales mensuales.

    Args:
        df_balance: Balances mensuales, ingresos y gastos.
        output_path: Ruta del archivo de imagen que se va a crear.
    """
    x = np.arange(len(df_balance['mes']))

    fig, (ax1, ax2) = plt.subplots(
        2,
        1,
        figsize=(10, 7),
        sharex=True,
        gridspec_kw={'height_ratios': [4, 2]},
    )

    # Panel superior: Balance Neto
    ax1.plot(
        x,
        df_balance['balance_neto'],
        color='blue',
        linewidth=2,
        marker='o',
        label='Balance Neto',
    )
    ax1.axhline(
        0, color='gray', linestyle=':', linewidth=2
    )  # Línea de referencia en 0
    ax1.set_title('Balance Mensual del Condominio')
    ax1.set_ylabel('Balance Neto (USD)')
    ax1.grid(axis='y', linestyle='--', alpha=0.5)
    ax1.legend()

    # Panel inferior, barras de ingresos vs egresos
    ax2.bar(
        x - 0.175,
        df_balance['total_ingresos'],
        width=0.35,
        label='Total Ingresos',
        color='seagreen',
    )
    ax2.bar(
        x + 0.175,
        df_balance['total_gastos'],
        width=0.35,
        label='Total Gastos',
        color='crimson',
    )
    ax2.set_xlabel('Mes')
    ax2.set_ylabel('Monto (USD)')
    ax2.grid(axis='y', linestyle='--', alpha=0.5)
    ax2.legend(loc="lower left", bbox_to_anchor=(
        0, 1.02), ncol=2, frameon=False)

    ax2.set_xticks(x)
    ax2.set_xticklabels(df_balance['mes'])

    plt.tight_layout()
    fig.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close(fig)


def plot_anomalias_categoria(df_gastos_tagged: pd.DataFrame, output_path: Path) -> None:
    """Genera y guarda un gráfico de gastos por categoría con anomalías.

    Args:
        df_gastos_tagged: Gastos etiquetados con la columna ``es_anomalia``.
        output_path: Ruta del archivo de imagen que se va a crear.
    """
    anomalias = df_gastos_tagged[df_gastos_tagged['es_anomalia']]
    normales = df_gastos_tagged[~df_gastos_tagged['es_anomalia']]
    plt.figure(figsize=(10, 6))
    plt.scatter(normales['categoria'], normales['monto_usd'],
                color='green', label='Normal')
    plt.scatter(anomalias['categoria'],
                anomalias['monto_usd'], color='red', label='Anomalía')
    plt.xlabel('categoria')
    plt.ylabel('Monto (USD)')
    plt.title('Dispersión de Gastos por Categoría')
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()


def plot_ranking_morosidad(df_morosidad: pd.DataFrame, output_path: Path) -> None:
    """Genera y guarda el ranking de deuda acumulada por unidad.

    Args:
        df_morosidad: Morosidad acumulada por unidad.
        output_path: Ruta del archivo de imagen que se va a crear.
    """
    plt.figure(figsize=(10, 6))
    plt.barh(df_morosidad['unidad'],
             df_morosidad['deuda_acumulada'], color='blue')
    plt.xlabel('Deuda Acumulada (USD)')
    plt.ylabel('Unidad')
    plt.title('Ranking de Morosidad por Unidad')
    plt.tight_layout()
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()


def generate_audit_charts(
    df_balance: pd.DataFrame,
    df_gastos_tagged: pd.DataFrame,
    df_morosidad: pd.DataFrame,
    output_dir: Path
) -> list[Path]:
    """Genera los gráficos de auditoría y devuelve sus rutas.

    Args:
        df_balance: Balances mensuales, ingresos y gastos.
        df_gastos_tagged: Gastos etiquetados con la columna ``es_anomalia``.
        df_morosidad: Morosidad acumulada por unidad.
        output_dir: Directorio donde se guardarán los gráficos.

    Returns:
        Rutas de los archivos de imagen generados.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    paths = []

    # Gráfico de balance mensual
    balance_path = output_dir / "balance_mensual.png"
    plot_balance_mensual(df_balance, balance_path)
    paths.append(balance_path)

    # Gráfico de anomalías por categoría
    anomalias_path = output_dir / "anomalias_categoria.png"
    plot_anomalias_categoria(df_gastos_tagged, anomalias_path)
    paths.append(anomalias_path)

    # Gráfico de ranking de morosidad
    morosidad_path = output_dir / "ranking_morosidad.png"
    plot_ranking_morosidad(df_morosidad, morosidad_path)
    paths.append(morosidad_path)

    return paths
