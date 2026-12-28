"""
Module for data transformations using Polars.

We need to take the "artists" column, which may contain multiple
artists in a single string (e.g., "Artist1, Artist2"), and split it
into multiple rows, each with a single artist.

"""

import polars as pl

def transform_data(df: pl.DataFrame) -> pl.DataFrame:
    """Apply a series of transformations to the input DataFrame.

    Transformations should include:
    - Splitting any "compound" artists column into multiple rows (if applicable)

    Args:
        df (pl.DataFrame): Input Polars DataFrame.

    Returns:
        pl.DataFrame: Transformed Polars DataFrame.
    """

    # TODO: Uncomment & implement the required transformations. You should
    # call str.split() with the appropriate delimiter between artists.
    # This code will take the "artists" column, split the string into
    # multiple artists, and put the list into artists2.
    #
    # Then we "explode" artists2 (creating one row per artist), drop
    # the original artists column, and rename artists2 back to artists.
    ########

    # df = df.with_columns(
    #         pl.col("artists").str.split("** fill in here **").alias("artists2")
    #     ).explode("artists2").drop("artists").rename({"artists2": "artists"})

    return df
