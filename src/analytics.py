import pandas as pd

def _compute_payment_breakdown(
    df_ingresos: pd.DataFrame
) -> pd.DataFrame:
    """
    Calcula la deuda, el saldo a favor y el monto
    aplicado a la cuota de cada registro mensual.
    """

    df = df_ingresos.copy()

    df["deuda_mensual"] = (
        df["cuota_esperada_usd"] - df["monto_pagado_usd"]
    ).clip(lower=0)

    df["saldo_a_favor_usd"] = (
        df["monto_pagado_usd"] - df["cuota_esperada_usd"]
    ).clip(lower=0)

    df["monto_aplicado_usd"] = (
        df["monto_pagado_usd"] - df["saldo_a_favor_usd"]
    )

    return df

def compute_monthly_balance(df_gastos: pd.DataFrame, df_ingresos: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula el balance financiero por mes correspondiente.

    Distingue entre ingresos recibidos, cuotas esperadas,
    ingresos aplicados, deuda mensual y saldos a favor.

    Calcula el balance neto, el balance del período sin
    excedentes y el balance acumulado de los períodos analizados.

    El balance acumulado no representa necesariamente el
    saldo bancario real del condominio.
    """
    gastos_mensuales = df_gastos.groupby(
        "mes_periodo", as_index=False
    )["monto_usd"].sum()

    gastos_mensuales = gastos_mensuales.rename(
        columns={
            "mes_periodo": "mes",
            "monto_usd": "total_gastos"
        }
    )

    df = _compute_payment_breakdown(df_ingresos)

    ingresos_mensuales = df.groupby(
        "mes_correspondiente", as_index=False
    ).agg(
        total_ingresos=("monto_pagado_usd", "sum"),
        cuotas_esperadas=("cuota_esperada_usd", "sum"),
        ingresos_aplicados=("monto_aplicado_usd", "sum"),
        deuda_mensual=("deuda_mensual", "sum"),
        saldo_a_favor_usd=("saldo_a_favor_usd", "sum")
    )

    ingresos_mensuales = ingresos_mensuales.rename(
        columns={"mes_correspondiente": "mes"}
    )

    balance = pd.merge(
        ingresos_mensuales,
        gastos_mensuales,
        on="mes",
        how="outer"
    )

    balance = balance.fillna(0)

    balance["balance_neto"] = (
            balance["total_ingresos"] - balance["total_gastos"]
    )

    balance["balance_del_periodo"] = (
            balance["ingresos_aplicados"] - balance["total_gastos"]
    )

    balance = balance.sort_values(
        by="mes",
        ignore_index=True
    )

    balance["balance_acumulado"] = (
        balance["balance_neto"].cumsum()
    )

    return balance[[
        "mes",
        "total_ingresos",
        "total_gastos",
        "balance_neto",
        "cuotas_esperadas",
        "ingresos_aplicados",
        "deuda_mensual",
        "saldo_a_favor_usd",
        "balance_del_periodo",
        "balance_acumulado"
    ]]

def summarize_expenses_by_category(df_gastos: pd.DataFrame) -> pd.DataFrame:
    """
    Agrupa los gastos por categoría y calcula el conteo
    de facturas, total, promedio, mediana y porcentaje
    respecto al gasto total. Ordenado de mayor a menor gasto total.
    """
    resumen = df_gastos.groupby(
        "categoria", as_index=False
    ).agg(
        conteo_facturas=("monto_usd", "size"),
        total_usd=("monto_usd", "sum"),
        promedio_usd=("monto_usd", "mean"),
        mediana_usd=("monto_usd", "median")
    )

    total_gastos = resumen["total_usd"].sum()

    if total_gastos > 0:
        resumen["porcentaje_total_pct"] = (
                resumen["total_usd"] / total_gastos * 100
        ).round(2)
    else:
        resumen["porcentaje_total_pct"] = 0.0

    resumen = resumen.sort_values(
        by="total_usd",
        ascending=False,
        ignore_index=True
    )

    return resumen

def compute_delinquency_by_unit(df_ingresos: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula las cuotas esperadas, los pagos realizados,
    la deuda acumulada, los pagos aplicados, los saldos
    a favor y la tasa de morosidad por unidad.

    La deuda se calcula individualmente por mes.
    Los pagos excedentes no compensan automáticamente
    las deudas de otros períodos.

    Ordenado de mayor a menor deuda acumulada.
    """
    df = _compute_payment_breakdown(df_ingresos)

    resumen = df.groupby(
        "unidad", as_index=False
    ).agg(
        cuotas_esperadas=("cuota_esperada_usd", "sum"),
        total_pagado=("monto_pagado_usd", "sum"),
        deuda_acumulada=("deuda_mensual", "sum"),
        total_aplicado=("monto_aplicado_usd", "sum"),
        saldo_a_favor_usd=("saldo_a_favor_usd", "sum")
    )

    resumen["tasa_morosidad_pct"] = (resumen["deuda_acumulada"] / resumen["cuotas_esperadas"] * 100).fillna(0).round(2)

    resumen = resumen.sort_values(
        by="deuda_acumulada",
        ascending=False,
        ignore_index=True
    )

    return resumen
