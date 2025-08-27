import os
import kaggle
from kaggle.api.kaggle_api_extended import KaggleApi

# Load from env (dotenv or manually set)
api = KaggleApi()
api.authenticate()

# Download a dataset (unzipped)
api.dataset_download_files('psparks/instacart-market-basket-analysis', path='data/', unzip=True)