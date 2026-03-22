import pandas as pd
import os

EXTRACT_DIR = "data/extracted"
OUTPUT_FILE = "data/processed/final_dataset.csv"

def process_all_data():
    all_data = []

    for root, dirs, files in os.walk(EXTRACT_DIR):
        for file in files:
            if file.endswith(".csv"):
                path = os.path.join(root, file)

                try:
                    df = pd.read_csv(path)

                    # Normalize column names
                    df.columns = [c.lower() for c in df.columns]

                    # Try mapping columns
                    if 'close' in df.columns:
                        df['asset_id'] = file.split('.')[0]
                        df['asset_type'] = detect_asset_type(file)

                        df = df.rename(columns={
                            'open': 'open',
                            'high': 'high',
                            'low': 'low',
                            'close': 'close',
                            'volume': 'volume'
                        })

                        if 'date' not in df.columns:
                            continue

                        df = df[['asset_id', 'date', 'open', 'high', 'low', 'close', 'volume', 'asset_type']]

                        all_data.append(df)

                except Exception as e:
                    print(f"Skipping {file}: {e}")

    final_df = pd.concat(all_data)
    final_df.to_csv(OUTPUT_FILE, index=False)

    print("Final dataset created!")

def detect_asset_type(filename):
    name = filename.lower()

    if "gold" in name:
        return "GOLD"
    elif "silver" in name:
        return "SILVER"
    elif "stock" in name:
        return "STOCK"
    elif "fund" in name:
        return "MUTUAL_FUND"
    else:
        return "STOCK"

if __name__ == "__main__":
    process_all_data()