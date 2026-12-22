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
    df_ipca = pd.DataFrame(data_cdi)
    df_cdi = pd.DataFrame(data_cdi)

    # Garante os tipos (data e número) em cada uma
    for df in (df_selic, df_ipca, df_cdi):
        df["date"] = pd.to_datetime(df["date"])
        df["value"] = pd.to_numeric(df["value"])

    print("SELIC:")
    print(df_selic.head())

    print("\nIPCA:")
    print(df_ipca.head())

    print("\nCDI:")
    print(df_cdi.head()) 

if __name__ == "__main__":
    asyncio.run(main())