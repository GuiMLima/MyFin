import pandas as pd
import asyncio
from services.bcb_client import get_selic_target, get_ipca, get_CDI_rate

async def main():
    # Busca os 3 indicadores reais do Banco Central em paralelo
    data_selic, data_ipca, data_cdi = await asyncio.gather(
        get_selic_target(),
        get_ipca(),
        get_CDI_rate(),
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
    
    df_final = df_final[["date", "indicator", "value", "unit"]]
    
    print(df_final.info())
    print(df_final.head())
    print(df_final[df_final["indicator"] == "IPCA_12M"])
    print(df_final.tail())
    print(df_final.isnull().sum()) 
    

if __name__ == "__main__":
    asyncio.run(main())