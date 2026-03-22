import zipfile
import os

RAW_DIR = "data/raw"
EXTRACT_DIR = "data/extracted"

def extract_all_zips():
    for file in os.listdir(RAW_DIR):
        if file.endswith(".zip"):
            zip_path = os.path.join(RAW_DIR, file)
            extract_path = os.path.join(EXTRACT_DIR, file.replace(".zip", ""))

            os.makedirs(extract_path, exist_ok=True)

            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(extract_path)

            print(f"Extracted: {file}")

if __name__ == "__main__":
    extract_all_zips()