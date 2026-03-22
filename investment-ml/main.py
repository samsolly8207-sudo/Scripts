import pandas as pd
import os

from src.models.train_model import train
from src.features.build_features import add_features
from src.features.build_targets import add_targets

DATA_PATH = "data/processed/final_dataset.csv"


def prepare_data():
    print("Preparing data...")

    df = pd.read_csv(DATA_PATH)

    # Add features
    df = add_features(df)

    # Add targets
    df = add_targets(df)

    # Save processed dataset
    df.to_csv(DATA_PATH, index=False)

    print("Data preparation completed!")


def is_data_prepared():
    if not os.path.exists(DATA_PATH):
        return False

    df_sample = pd.read_csv(DATA_PATH, nrows=5)

    # Check if features already exist
    return 'returns' in df_sample.columns and 'target_return' in df_sample.columns


if __name__ == "__main__":

    if not is_data_prepared():
        prepare_data()
    else:
        print("Data already prepared, skipping preparation...")

    # Train models
    train()