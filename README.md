# EggPrice India API

A lightweight FastAPI microservice that fetches live daily suggested and prevailing egg rates across India from the National Egg Co-ordination Committee (`e2necc.com`) portal and serves them as clean JSON.

## Features

- **Real-Time NECC Data:** Scrapes the latest published daily egg rates directly from `e2necc.com`.
- **IST Timezone Aware:** Uses `Asia/Kolkata` (`zoneinfo`) to ensure accurate date, month, and year metadata regardless of server timezone.
- **Simple REST Interface:** Query any listed production or consumption center (such as `Namakkal`, `Chennai`, `Hyderabad`, or `Bengaluru`) via a single `GET` request.
- **Serverless Ready:** Configured for zero-fuss deployment on Vercel.

## Tech Stack

- **Framework:** FastAPI
- **HTTP Client:** Requests
- **HTML Parser:** BeautifulSoup4 & lxml
- **Timezone Handling:** Python `zoneinfo` + `tzdata`

## API Endpoints

### Health Check

```http
GET https://<your-deployment-url>.vercel.app/
```
### Response
```json
{
  "Status": "Live"
}
```
### Get Latest Egg Price by Place

```http
GET https://<your-deployment-url>.vercel.app/pricet/Namakkal
```
### Response

```json
{
  "price": "540",
  "date": 2,
  "month": 12,
  "year": 2026
}
```


