from typing import Optional
import kagglehub
import os
import shutil
import polars as pl

def get_spotify_dataset() -> str:
    """
    Download the dataset from Kaggle if it doesn't already exist locally
    """
    if os.path.exists("homework-0/"):
        PATH = "homework-0/data/spotify-tracks-dataset.csv"
    else:
        PATH = "data/spotify-tracks-dataset.csv"

    if not os.path.exists(PATH):
        # Download latest version
        path = kagglehub.dataset_download("maharshipandya/-spotify-tracks-dataset")

        shutil.copy(os.path.join(path, "dataset.csv"), PATH)
        
    return PATH

def load_spotify_data(limit: int = 1000) -> Optional[pl.DataFrame]:
    """Load the Spotify dataset using the existing loader and prepare it.

    Returns a Polars DataFrame sorted by popularity (descending).
    """
    data_path = get_spotify_dataset()
    df = pl.read_csv(data_path)
    if 'popularity' in df.columns:
        df = df.with_columns(pl.col('popularity').cast(pl.Int64))
    # Many songs share a popularity. Break ties too, so everyone gets the same rows in the same order.
    df = df.sort(['popularity', 'track_id', 'track_genre'], descending=[True, False, False], maintain_order=True)
    return df.head(limit) if limit is not None else df
