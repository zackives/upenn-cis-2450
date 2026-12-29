"""Dashboard (Dash + Polars) for exploring movies and TV shows.

Run: python dashboard.py
"""

from dash import Dash, html, dcc, dash_table
from dash.dependencies import Input, Output
import plotly.express as px
import polars as pl

from data.data_loader import load_title_data
from transformations.transformations import transform_data

DISPLAY_COLS = ["title", "type", "year", "genres", "rating", "votes"]


def create_app() -> Dash:
    app = Dash(__name__)

    # titles_df has one row per title. by_genre_df should have one row per title and genre,
    # once transform_data works.
    titles_df = load_title_data(limit=1000)
    by_genre_df = transform_data(titles_df)

    genres = by_genre_df["genres"].drop_nulls().unique().sort().to_list()
    rating_min, rating_max = float(titles_df["rating"].min()), float(titles_df["rating"].max())

    def make_chart(df: pl.DataFrame):
        chart_df = df.head(10).select(["title", "votes"]).to_pandas()
        fig = px.bar(
            chart_df,
            x="votes",
            y="title",
            orientation="h",
            title="Top 10 Titles by Number of Votes",
            labels={"votes": "Votes", "title": "Title"},
        )
        fig.update_layout(margin=dict(l=10, r=10, t=40, b=10), height=420)
        fig.update_yaxes(autorange="reversed")
        return fig

    app.layout = html.Div([
        html.Div([
            html.H1("CIS 2450 — Big Data Analytics", className="header-bar"),
            html.Div("Welcome to Big Data Analytics for Spring 2027!", style={"opacity": 0.9}),
        ]),

        html.Div([
            html.Div([
                html.H3("Enter a message below", className="subheader"),
                dcc.Input(id="custom-message-input", type="text", value="Hello, Penn!"),
                html.Div(id="custom-message-output", style={"marginTop": "10px", "fontWeight": "100"}),
            ], className="card"),

            html.Div([
                html.Label("Filter by genre:"),
                dcc.Dropdown(id="genre-dropdown", options=genres, multi=False, placeholder="Select genre"),
                html.Label("Rating range:"),
                dcc.RangeSlider(
                    id="rating-slider",
                    min=rating_min,
                    max=rating_max,
                    value=[rating_min, rating_max],
                    marks={rating_min: str(rating_min), rating_max: str(rating_max)},
                    step=0.1,
                ),
            ], className="card"),

            html.Div([
                html.H3("Most-Voted Titles", style={"marginTop": 0}),
                dcc.Graph(id="votes-chart"),
            ], className="card"),

            html.Div([
                html.H3(id="table-heading", style={"marginTop": 0}),
                dash_table.DataTable(
                    id="titles-table",
                    columns=[{"name": col.title(), "id": col} for col in DISPLAY_COLS],
                    page_size=10,
                    style_table={"overflowX": "auto"},
                ),
            ], className="card"),

            html.Div("Information courtesy of IMDb (https://www.imdb.com). Used with permission."),
        ], className="container"),
    ])

    @app.callback(
        Output("custom-message-output", "children"),
        Input("custom-message-input", "value"),
    )
    def update_message(value: str) -> str:
        return f"Customized Message: {value}"

    @app.callback(
        Output("titles-table", "data"),
        Output("votes-chart", "figure"),
        Output("table-heading", "children"),
        Input("genre-dropdown", "value"),
        Input("rating-slider", "value"),
    )
    def update_table_and_chart(genre, rating_range):
        # With no genre selected, show each title once.
        df = by_genre_df.filter(pl.col("genres") == genre) if genre else titles_df
        if rating_range:
            df = df.filter(pl.col("rating").is_between(rating_range[0], rating_range[1]))
        table = df.select(DISPLAY_COLS).to_dicts()
        return table, make_chart(df), f"{len(table)} titles"

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
