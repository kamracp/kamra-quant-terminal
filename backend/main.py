from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
import asyncio
import json
import random
from datetime import datetime

app = FastAPI()

# -------------------------------
# CORS SETTINGS
# -------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# HOME ROUTE
# -------------------------------

@app.get("/")
async def home():

    return {
        "message": "Kamra Quant AI Terminal Backend Running"
    }

# -------------------------------
# DUMMY LIVE MARKET DATA
# -------------------------------

market_data = {
    "RELIANCE": 1361.80,
    "TCS": 3245.50,
    "INFY": 1456.20,
    "HDFCBANK": 1688.40,
    "NIFTY50": 24550.30
}

# -------------------------------
# WEBSOCKET
# -------------------------------

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await websocket.accept()

    print("Client Connected")

    try:

        while True:

            # Simulate live price movement
            market_data["RELIANCE"] += random.uniform(-2, 2)
            market_data["TCS"] += random.uniform(-3, 3)
            market_data["INFY"] += random.uniform(-2, 2)
            market_data["HDFCBANK"] += random.uniform(-2, 2)
            market_data["NIFTY50"] += random.uniform(-10, 10)

            data = {
                "RELIANCE": round(market_data["RELIANCE"], 2),
                "TCS": round(market_data["TCS"], 2),
                "INFY": round(market_data["INFY"], 2),
                "HDFCBANK": round(market_data["HDFCBANK"], 2),
                "NIFTY50": round(market_data["NIFTY50"], 2),
                "time": datetime.now().strftime("%H:%M:%S")
            }

            # Send data to frontend
            await websocket.send_text(json.dumps(data))

            print("Data Sent:", data)

            await asyncio.sleep(1)

    except Exception as e:

        print("Connection Closed")
        print(e)