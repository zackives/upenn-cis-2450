"""Load movie and TV data from IMDb.

Information courtesy of IMDb (https://www.imdb.com). Used with permission.

IMDb publishes these files for personal and non-commercial use and refreshes them
every day: https://data.imdb.com/non-commercial-datasets
"""

import os
from pathlib import Path

import polars as pl
import requests

IMDB_URL = "https://datasets.imdbws.com/"
DATA_DIR = Path(__file__).resolve().parent

# Keep only well-known movies and shows. The full file has more than 13 million rows.
TITLE_TYPES = ["movie", "tvSeries", "tvMiniSeries", "tvMovie"]
MIN_VOTES = 5000


def _download(filename: str) -> Path:
    """Download one IMDb file, unless it is already here."""
    path = DATA_DIR / filename
    if not path.exists():
        print(f"Downloading {filename} from IMDb...")
        partial = path.with_name(filename + ".part")
        with requests.get(IMDB_URL + filename, stream=True, timeout=60) as response:
            response.raise_for_status()
            with open(partial, "wb") as f:
                for chunk in response.iter_content(chunk_size=1 << 20):
                    f.write(chunk)
        # Rename at the end, so an interrupted download is never mistaken for a full one.
        os.replace(partial, path)
    return path


def _scan_imdb(filename: str) -> pl.LazyFrame:
    """Plan to read a tab-separated IMDb file. Missing values are written as \\N, and quotes are ordinary text."""
    return pl.scan_csv(
        _download(filename),
        separator="\t",
        null_values="\\N",
        quote_char=None,
        infer_schema=False,
    )


def get_titles() -> Path:
    """Build titles.parquet the first time, then reuse it. Delete the file to get today's data."""
    path = DATA_DIR / "titles.parquet"
    if not path.exists():
        ratings = _scan_imdb("title.ratings.tsv.gz").select(
            pl.col("tconst").alias("title_id"),
            pl.col("averageRating").cast(pl.Float64).alias("rating"),
            pl.col("numVotes").cast(pl.Int64).alias("votes"),
        ).filter(pl.col("votes") >= MIN_VOTES)

        basics = _scan_imdb("title.basics.tsv.gz").select(
            pl.col("tconst").alias("title_id"),
            pl.col("primaryTitle").alias("title"),
            pl.col("titleType").alias("type"),
            pl.col("startYear").cast(pl.Int64).alias("year"),
            pl.col("genres"),
        ).filter(pl.col("type").is_in(TITLE_TYPES))

        # Nothing has been read yet. The streaming engine works through the files in pieces,
        # so they never have to fit in memory all at once.
        titles = basics.join(ratings, on="title_id").sort("title_id").collect(engine="streaming")
        titles.write_parquet(path)
        # The large download is no longer needed.
        (DATA_DIR / "title.basics.tsv.gz").unlink()
        (DATA_DIR / "title.ratings.tsv.gz").unlink()
    return path


def load_title_data(limit: int | None = 1000) -> pl.DataFrame:
    """Load movies and shows, most votes first.

    Many titles share a vote count. Ties are broken by title_id, so the order is always the same.
    """
    df = pl.read_parquet(get_titles()).sort(["votes", "title_id"], descending=[True, False])
    return df.head(limit) if limit is not None else df
