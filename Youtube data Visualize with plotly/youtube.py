import pandas as pd
import plotly.express as px

# Read the CSV file (adjust the path to your file location)
df = pd.read_csv('most_subscribed_youtube_channels.csv')

# Data cleaning
df = df.replace(',', '', regex=True)

# Create visualizations
fig = px.histogram(df, x='subscribers', title='Subscriber Count')
# fig.show()

fig1 = px.pie(df, values='subscribers', names='category', title='YouTube Categories')
# fig1.show()

fig3 = px.box(df, y='started', title='Years Started')
# fig3.show()

fig.write_html("subscriber_histogram.html")
fig1.write_html("category_pie.html")
fig3.write_html("years_box.html")