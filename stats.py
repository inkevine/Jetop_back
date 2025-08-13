from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd

app = FastAPI()

# Allow CORS for frontend (adjust origins as needed)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load data once at startup
data = pd.read_csv('air_data_cleaned.csv')

# Ensure Overall_Rating is numeric and handle errors
data['Overall_Rating'] = pd.to_numeric(data['Overall_Rating'], errors='coerce')

@app.get("/stats")
def get_stats():
    total_reviews = data.shape[0]
    avg_rating = round(data['Overall_Rating'].mean(skipna=True), 2)  # round to 2 decimals
    return {
        "total_reviews": total_reviews,
        "average_rating": avg_rating
    }
