from fastapi import FastAPI, Query
import requests
import os

app = FastAPI(title="Farmer Market Price API")

BASE_URL = "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070"
API_KEY = os.environ.get("579b464db66ec23bdd000001332c36f024f34bb07cb98b5cc6e8fdd9")  # keep API key safe

@app.get("/request")
def get_price(
    commodity: str = Query(...),
    state: str = Query("Maharashtra"),
    market: str = Query(...)
):
    if not API_KEY:
        return {"error": "Server misconfigured: DATA_GOV_API_KEY not set"}

    params = {
        "api-key": API_KEY,
        "format": "json",
        "filters[commodity]": commodity,
        "filters[state]": state,
        "filters[market]": market,
        "limit": 1
    }
    try:
        r = requests.get(BASE_URL, params=params, timeout=10)
        r.raise_for_status()
        data = r.json()
        if "records" not in data or len(data["records"]) == 0:
            return {"error": f"No data for {commodity} in {market}, {state}"}
        rec = data["records"][0]
        return {
            "commodity": rec.get("commodity"),
            "state": rec.get("state"),
            "district": rec.get("district"),
            "market": rec.get("market"),
            "arrival_date": rec.get("arrival_date"),
            "min_price": rec.get("min_price"),
            "max_price": rec.get("max_price"),
            "modal_price": rec.get("modal_price"),
        }
    except Exception as e:
        return {"error": str(e)}
