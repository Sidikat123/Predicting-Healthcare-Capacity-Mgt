from huggingface_hub import HfApi
from dotenv import load_dotenv
import os


load_dotenv
api=HfApi(token=os.getenv("HF_TOKEN"))

try:
    api.upload_file(
        path_or_fileobj="../model\sarimax_weekly_model.joblib",
        path_in_repo="sarimax_weekly_model.joblib", 
        repo_id="Sidikat123/MedOptix-Admission-Model",
        repo_type="model",
    )
except Exception as e:
    print(f"Upload failed: {str(e)}")