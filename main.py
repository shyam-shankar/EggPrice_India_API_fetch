from fastapi import FastAPI
import requests
from datetime import datetime
from zoneinfo import ZoneInfo
from bs4 import BeautifulSoup
import json
app = FastAPI()

@app.get("/")
def root():
    return {"Status":"Live"}

@app.get("/pricet/{place}")
def price_today(place: str):
    today = datetime.now(ZoneInfo("Asia/Kolkata")).date()
    mth = today.month
    yr = today.year
    #payload = f"ddlMonth=${str(mth)}&ddlYear=${str(yr)}&rblReportType=DailyReport&btnReport=Get+Sheet"
    response = requests.post(
        "https://www.e2necc.com/home/eggprice",
        #data = payload,
        timeout=10,
        headers={
            "User-Agent": (
            "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101"
            " Firefox/128.0"
                ),
            "Referer": "https://www.e2necc.com/home/eggprice",
            "Origin": "https://www.e2necc.com",
        }
        )
    html_text = response.text

    soup = BeautifulSoup(html_text,"lxml")
    val = ""
    found = False
    for row in soup.select("table tr"):
        cells = [td.get_text(strip=True) for td in row.select("th, td")]
        for i in range(len(cells)):
            if (cells[i] == "-" or (cells[i] != "-" and i == len(cells) - 1)) and (
                place in cells
            ):
                val = cells[i-1]
                found = True
                break
        if found:
            break

    return {
            "price":int(val),
            "date":today.day,
            "month":today.month,
            "year":today.year
        }
    