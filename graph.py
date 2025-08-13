from fastapi import FastAPI
from fastapi.responses import FileResponse
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

app = FastAPI()

# Load data once at startup
data = pd.read_csv('air_data_cleaned.csv')

# Helper to save and respond
def save_and_respond(filename: str):
    os.makedirs("plots", exist_ok=True)
    filepath = f"plots/{filename}"
    plt.savefig(filepath)
    plt.close()
    return FileResponse(filepath)

@app.get("/histogram")
def histogram():
    plt.figure(figsize=(10, 6))
    plt.hist(data['Overall_Rating'], bins=10, color='skyblue', edgecolor='black')
    plt.title('Histogram of Overall Ratings')
    plt.xlabel('Overall Rating')
    plt.ylabel('Frequency')
    plt.grid(axis='y', alpha=0.75)

    return save_and_respond("histogram.png")

@app.get("/bar")
def bar():
    data_subset = data.head(100)
    plt.figure(figsize=(12, 6))
    data_subset.groupby('Aircraft')['Overall_Rating'].mean().plot(kind='bar', color='orange')
    plt.title('Average Overall Rating by Aircraft (First 100 Entries)')
    plt.xlabel('Aircraft')
    plt.ylabel('Average Overall Rating')
    plt.xticks(rotation=90)
    plt.grid(axis='y', alpha=0.75)

    return save_and_respond("bar_chart.png")

