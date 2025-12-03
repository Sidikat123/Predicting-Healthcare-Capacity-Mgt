import requests
from dotenv import load_dotenv
from fastapi import FastAPI
import os

# Load environment variables
load_dotenv()

api_base = os.getenv('base_url')

# Initialize FastAPI app
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "API is running"}

@app.get("/admissions/csv")
def get_admissions():
    return {"data": "This is where CSV data would be served or processed."}

# Function to call external API and save result
def api_call(endpoint, filename):
    try:
        api = f"{api_base}{endpoint}"
        print("Calling:",api)
        response = requests.get(api)

        if response.status_code == 200:
            data = response.content

            os.makedirs("Dataset", exist_ok=True)  # Ensure folder exists
            file_path = os.path.join("Dataset", filename)

            with open(file_path, "wb") as f:
                f.write(data)
        else:
            print("We are not able to call the endpoint. Status code:", response.status_code)

    except Exception as e:
        print("Error:", str(e))

# API endpoints and output filenames
api_data = {
    'admissions/csv': 'main_admissions.csv',
    'daily-metrics/csv': 'main_daily_metrics.csv'
}

# Loop through endpoints
for endpoint, filename in api_data.items():
    api_call(endpoint, filename)

# Prevent code from auto-running on import
if __name__ == "__main__":
    for endpoint, filename in api_data.items():
        api_call(endpoint, filename)