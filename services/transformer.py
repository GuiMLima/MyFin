import pandas as pd
import asyncio
from services.bcb_client import get_selic_target, get_ipca, get_CDI_rate
from datetime import date

async def get_indicators_dataframe(
    start_date: date | None = None,
    end_date: date | None = None,        
) -> pd.DataFrame:
    
    # Busca os 3 indicadores reais do Banco Central em paralelo
    data_selic, data_ipca, data_cdi = await asyncio.gather(
        get_selic_target(start_date=start_date, end_date=end_date),
        get_ipca(start_date=start_date, end_date=end_date),
        get_CDI_rate(start_date=start_date, end_date=end_date),
    )

    # Cria uma tabela para cada indicador
    df_selic = pd.DataFrame(data_selic)
    df_selic["indicator"] = "SELIC"
    df_selic["unit"] = "% a.a."

    df_ipca = pd.DataFrame(data_ipca)
    df_ipca["indicator"] = "IPCA_12M"
    df_ipca["unit"] = "% 12M"
    
    df_cdi = pd.DataFrame(data_cdi)
    df_cdi["indicator"] = "CDI"
    df_cdi["unit"] = "% a.a."

    # Garante os tipos (data e número) em cada uma
    for df in (df_selic, df_ipca, df_cdi):
        df["date"] = pd.to_datetime(df["date"])
        df["value"] = pd.to_numeric(df["value"])

    df_final = pd.concat([df_selic, df_ipca, df_cdi], ignore_index=True)

    df_final = df_final.dropna()
    
    df_final = df_final[["date", "indicator", "value", "unit"]]
    
    return df_final 
    

if __name__ == "__main__":
    asyncio.run(get_indicators_dataframe())