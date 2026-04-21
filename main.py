from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import random
from datetime import datetime

app = FastAPI(
    title="CaneVision AI (Demo)",
    description="Real-time sugarcane quality prediction using AI (Demo Version)",
    version="1.0"
)

# Allow all origins (for demo)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# Helper Functions (Demo Logic)
# -------------------------------

def get_quality(pol):
    if pol >= 12:
        return "Premium"
    elif pol >= 10:
        return "Excellent"
    elif pol >= 8:
        return "Good"
    elif pol >= 6:
        return "Average"
    else:
        return "Poor"

def get_price(pol):
    if pol >= 12:
        return 3600
    elif pol >= 10:
        return 3200
    elif pol >= 8:
        return 2900
    elif pol >= 6:
        return 2600
    else:
        return 2000

# -------------------------------
# Routes
# -------------------------------

@app.get("/")
def home():
    return FileResponse("dashboard.html")

@app.get("/health")
def health():
    return {
        "status": "ok",
        "mode": "demo",
        "message": "CaneVision AI demo is running"
    }

@app.get("/predict")
def predict():
    """
    Demo prediction (simulated)
    """
    pol = round(random.uniform(8.5, 13.5), 2)

    return {
        "timestamp": datetime.now().isoformat(),
        "pol_pct": pol,
        "quality": get_quality(pol),
        "price_per_ton": get_price(pol),
        "confidence": round(random.uniform(0.90, 0.98), 3),
        "inference_ms": round(random.uniform(20, 60), 2),
        "note": "Demo prediction (model abstracted)"
    }

@app.get("/simulate")
def simulate():
    """
    Simulates continuous sensor data
    """
    pol = round(random.uniform(8.5, 13.5), 2)

    return {
        "pol_pct": pol,
        "quality": get_quality(pol),
        "price_per_ton": get_price(pol),
        "simulated": True
    }