# backend/main.py
from fastapi import FastAPI
from fastapi.responses import FileResponse
import pandas as pd
import matplotlib.pyplot as plt
import os

app = FastAPI()

@app.get("/histogram")
def histogram():
    # Load the cleaned data
    data = pd.read_csv('cleaned.csv')

    # Create histogram
    plt.figure(figsize=(10, 6))
    plt.hist(data['Overall_Rating'], bins=10, color='skyblue', edgecolor='black')
    plt.title('Histogram of Overall Ratings')
    plt.xlabel('Overall Rating')
    plt.ylabel('Frequency')
    plt.grid(axis='y', alpha=0.75)

    # Save plot
    filepath = "histogram.png"
    plt.savefig(filepath)
    plt.close()

    # Serve image
    return FileResponse(filepath)
