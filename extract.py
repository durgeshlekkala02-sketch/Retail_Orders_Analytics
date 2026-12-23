import os
import zipfile
import kaggle

# Create data folder
os.makedirs("data", exist_ok=True)

# Download Kaggle dataset
kaggle.api.authenticate()

kaggle.api.dataset_download_files(
    "ankitbansal06/retail-orders",
    path="data",
    unzip=False
)

# Extract downloaded ZIP
zip_path = "data/retail-orders.zip"

with zipfile.ZipFile(zip_path, "r") as zip_ref:
    zip_ref.extractall("data")
print("Dataset downloaded and extracted successfully!")
