"""Dashboard (Dash + Polars) with a professional style.

This module provides a compact Dash application that mirrors the
functionality of the course Streamlit example but with a cleaner,
professional layout: header bar, centered container, styled input,
DataTable and a small bar chart for top tracks by popularity.

Run: python homework-0/dashboard.py
"""

from dash import Dash, html, dcc, dash_table
from dash.dependencies import Input, Output
import plotly.express as px
import polars as pl
import data.data_loader as data_loader
import penngrader as penngrader
from transformations.transformations import transform_data

def create_app() -> Dash:
	app = Dash(__name__)

	# Load data
	spotify_df = data_loader.load_spotify_data(limit=1000)
	display_cols = ['artists', 'album_name', 'track_name', 'track_genre', 'popularity']
	available_cols = [c for c in display_cols if c in spotify_df.columns]
	table_df = transform_data(spotify_df.select(available_cols)).to_pandas()

	# Interactive filter options
	# Ensure artist names are stripped of whitespace for dropdown and filtering
	artist_list = [str(a).strip() for a in table_df['artists'].explode() if isinstance(a, str) or isinstance(a, bytes)]
	artist_options = [{'label': a, 'value': a} for a in sorted(set(artist_list))]
	pop_min, pop_max = int(spotify_df['popularity'].min()), int(spotify_df['popularity'].max())

	# Chart for top 10 tracks (filtered)
	def make_chart(df):
		chart_df = df.head(10).select(['track_name', 'popularity']).to_pandas()
		if 'track_name' in chart_df.columns and 'popularity' in chart_df.columns:
			fig = px.bar(
				chart_df,
				x='popularity',
				y='track_name',
				orientation='h',
				title='Top 10 Tracks by Popularity',
				labels={'popularity': 'Popularity', 'track_name': 'Track'},
			)
			fig.update_layout(margin=dict(l=10, r=10, t=40, b=10), height=420)
			return fig
		return {}

	app.layout = html.Div([
		html.Div([
			html.H1('CIS 2450 — Big Data Analytics', className='header-bar'),
			html.Div('Welcome to Big Data Analytics for Spring 2026!', style={'opacity': 0.9})
		]),

		html.Div([
			html.Div([
				html.H3('Enter a message below', className='subheader'),
				dcc.Input(id='custom-message-input', type='text', value='Hello, Penn!'),
				html.Div(id='custom-message-output', style={'marginTop': '10px', 'fontWeight': '100'})
			], className='card'),

			html.Div([
				html.Label('Filter by artist:'),
				dcc.Dropdown(id='artist-dropdown', options=artist_options, multi=False, placeholder='Select artist'),
				html.Label('Popularity range:'),
				dcc.RangeSlider(id='popularity-slider', min=pop_min, max=pop_max, value=[pop_min, pop_max],
                    marks={pop_min: str(pop_min), pop_max: str(pop_max)}, step=1)
			], className='card'),

			html.Div([
				html.H3('Top Tracks Popularity Chart', style={'marginTop': 0}),
				dcc.Graph(id='popularity-chart')
			], className='card'),

			html.Div([
				html.H3('Top tracks by popularity', style={'marginTop': 0}),
				dash_table.DataTable(
					id='tracks-table',
					columns=[{"name": col.replace('_', ' ').title(), "id": col} for col in table_df.columns],
					data=table_df.to_dict('records'),
					page_size=10,
					style_table={'overflowX': 'auto'},
				)
			], className='card'),
		], className='container'),

	])

	@app.callback(
		Output('custom-message-output', 'children'),
		Input('custom-message-input', 'value')
	)
	def update_message(value: str) -> str:
		return f'Customized Message: {value}'

	@app.callback(
		Output('tracks-table', 'data'),
		Output('popularity-chart', 'figure'),
		Input('artist-dropdown', 'value'),
		Input('popularity-slider', 'value')
	)
	def update_table_and_chart(artist, pop_range):
		df = spotify_df
		if artist:
			df = df.filter(pl.col('artists').str.contains(artist))
		if pop_range:
			df = df.filter((pl.col('popularity') >= pop_range[0]) & (pl.col('popularity') <= pop_range[1]))
		table = df.select(available_cols).to_pandas().to_dict('records')
		fig = make_chart(df)
		return table, fig

	return app


if __name__ == '__main__':
	app = create_app()
	app.run(debug=True)

