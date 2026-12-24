import pandas as pd
from fastapi import FastAPI, Response
from datetime import date
from services.transformer import get_indicators_dataframe

app = FastAPI(title="MyFin API")

@app.get("/api/powerbi/data.csv")
async def get_powerbi_csv(
    start_date: date | None = None,
    end_date: date | None = None,
):
    df = await get_indicators_dataframe(start_date=start_date, end_date=end_date)
    csv_content = df.to_csv(index=False)
    return Response(
        content=csv_content,
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=myfin_indicators.csv"},
    )