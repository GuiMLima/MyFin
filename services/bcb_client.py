from datetime import date, datetime, timedelta
from typing import Any
import httpx

BCB_SGS_BASE_URL = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{series_code}/dados"


class BCBClientError(Exception):
    """Raised when the Banco Central SGS API fails or returns invalid/unparseable data."""


async def fetch_bcb_series(
    series_code: int,
    start_date: date | None = None,
    end_date: date | None = None,
    timeout: float = 10.0,
) -> list[dict[str, Any]]:
    """
    Fetches historical data from the Banco Central do Brasil (SGS) API.
    Validates date ranges, converts dates to ISO 8601 (YYYY-MM-DD),
    and catches both network/HTTP failures and malformed data errors.
    """
    end = end_date or date.today()
    start = start_date or (end - timedelta(days=365))

    if start > end:
        raise ValueError(f"start_date ({start}) cannot be after end_date ({end}).")

    if (end - start).days > 3652:
        raise ValueError("BCB API limits daily series queries to a maximum 10-year range.")

    url = BCB_SGS_BASE_URL.format(series_code=series_code)
    params = {
        "formato": "json",
        "dataInicial": start.strftime("%d/%m/%Y"),
        "dataFinal": end.strftime("%d/%m/%Y"),
    }

    async with httpx.AsyncClient(timeout=timeout) as client:
        try:
            response = await client.get(url, params=params)
            response.raise_for_status()
        except httpx.HTTPError as exc:
            raise BCBClientError(f"Network/HTTP error fetching BCB series {series_code}: {exc}") from exc

    try:
        raw_data = response.json()
        if not isinstance(raw_data, list):
            raise BCBClientError(f"Expected a JSON list for series {series_code}, got {type(raw_data).__name__}.")

        return [
            {
                "date": datetime.strptime(item["data"], "%d/%m/%Y").date().isoformat(),
                "value": float(item["valor"]),
            }
            for item in raw_data
        ]
    except (ValueError, KeyError, TypeError) as exc:
        raise BCBClientError(f"Failed to parse data for BCB series {series_code}: {exc}") from exc


async def get_selic_target(
    start_date: date | None = None,
    end_date: date | None = None,
) -> list[dict[str, Any]]:
    """Fetches Series 432: Copom Selic Target Rate (% per year)."""
    return await fetch_bcb_series(series_code=432, start_date=start_date, end_date=end_date)

async def get_ipca(
    start_date: date | None = None,
    end_date: date | None = None,
) -> list[dict[str, Any]]:
    """Fetches Series 13522: IBGE IPCA Rate accumulated."""
    return await fetch_bcb_series(series_code=13522, start_date=start_date, end_date=end_date)

async def get_CDI_rate(
    start_date: date | None = None,
    end_date: date | None = None,
) -> list[dict[str, Any]]:
    """Fetches Series 4389: Annualized CDI interbank rate (% per year), calculated by B3"""
    return await fetch_bcb_series(series_code=4389, start_date=start_date, end_date=end_date)

if __name__ == "__main__":
    import asyncio

    async def main():
        data_selic, data_ipca, data_cdi = await asyncio.gather(
            get_selic_target(),
            get_ipca(),
            get_CDI_rate(),
        )
        
        print(f"Records fetched for Selic:{len(data_selic)}")
        print("First:", data_selic[0])
        print("Latest:", data_selic[-1])

        print (f"Records fetched for IPCA:{len(data_ipca)}")
        print("First:", data_ipca[0])
        print("Latest:", data_ipca[-1])

        print (f"Records fetched for CDI:{len(data_cdi)}")
        print("First:", data_cdi[0])
        print("Latest:", data_cdi[-1])
        
    asyncio.run(main())