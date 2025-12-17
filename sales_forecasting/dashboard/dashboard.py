import pandas as pd
import plotly.express as px

df = pd.read_csv("../data/raw/Walmart.csv")

fig = px.line(
    df,
    x="Date",
    y="Weekly_Sales",
    title="Retail Sales Forecasting Dashboard"
)

fig.show()
