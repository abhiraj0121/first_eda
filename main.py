import uvicorn
from fastapi import FastAPI
from fastapi.responses import FileResponse
import pickle
import pandas as pd
import os

# Create FastAPI app
app = FastAPI()

# Load the pickle file once when the app starts
with open('pickle_file/country_counts.pkl', 'rb') as file:
    country_counts = pickle.load(file)

# Define an endpoint to return the pickled data
@app.get("/")
async def get_country_counts():
    # Convert to dictionary to make it JSON-serializable
    country_counts_dict = country_counts.to_dict()  # Pandas Series to dict
    print(country_counts_dict)
    return country_counts_dict

@app.get("/plot/")
async def get_boxplot_pkl():
    file_path = os.path.join("images", "salary_box_plot.png")
    return FileResponse(file_path, media_type='image/png')

@app.get("/bar_graph")
async def get_bargraph():
    file_path = os.path.join("images", "salary_bar_graph.png")
    return FileResponse(file_path, media_type='image/png')
    
    

if __name__ == '__main__':
    uvicorn.run(app, host='127.0.0.1', port=1111)