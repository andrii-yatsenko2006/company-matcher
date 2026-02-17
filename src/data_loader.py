import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

def load_datasets():
    """Load datasets from paths defined in the environment variables."""
    df1 = pd.read_csv(os.getenv('DATASET_1_PATH'))
    df2 = pd.read_csv(os.getenv('DATASET_2_PATH'))
    return df1, df2