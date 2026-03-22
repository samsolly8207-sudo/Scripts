📁 Project Structure
data/
├── raw/          # Original compressed files (.zip / .rar)
├── extracted/    # Extracted CSV files
├── processed/    # Final cleaned dataset

models/           # Trained ML models (.pkl files)
src/              # Source code (data processing, feature engineering)


1️⃣ Add Dataset
Place all compressed (rar or zip) dataset files into:
data/raw/

2️⃣ Extract Data and prepare data
using py files inside folder (extract_data.py and prepare_data.py)

📄 Output:
data/processed/final_dataset.csv

4️⃣ Train Models
Run:

python main.py

📊 Model Outputs
All trained models are saved in:
models/
📦 Example Files:
STOCK_return.pkl
STOCK_risk.pkl
STOCK_loss.pkl
GOLD_return.pkl
GOLD_risk.pkl
GOLD_loss.pkl
