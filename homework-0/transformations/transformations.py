"""
Module for data transformations using Polars.

We need to take the "genres" column, which may contain multiple
genres in a single string (e.g., "Action,Crime,Drama"), and split it
into multiple rows, each with a single genre.

"""

import polars as pl

def transform_data(df: pl.DataFrame) -> pl.DataFrame:
    """Apply a series of transformations to the input DataFrame.

    Transformations should include:
    - Splitting any "compound" genres column into multiple rows (if applicable)

    Args:
        df (pl.DataFrame): Input Polars DataFrame.

    Returns:
        pl.DataFrame: Transformed Polars DataFrame.
    """

    # TODO: Uncomment & implement the required transformations. You should
    # call str.split() with the appropriate delimiter between genres.
    # This code will take the "genres" column, split the string into
    # multiple genres, and put the list into genres2.
    #
    # Then we "explode" genres2 (creating one row per genre), drop
    # the original genres column, and rename genres2 back to genres.
    ########

    # df = df.with_columns(
    #         pl.col("genres").str.split("** fill in here **").alias("genres2")
    #     ).explode("genres2").drop("genres").rename({"genres2": "genres"})

    return df
