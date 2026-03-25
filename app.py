import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

df = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")

# clean data
df = df[["Department", "Attrition", "YearsAtCompany", "MonthlyIncome", "OverTime"]]

df = df.rename(columns={
    "Department": "department",
    "Attrition": "attrition",
    "YearsAtCompany": "tenure",
    "MonthlyIncome": "income",
    "OverTime": "overtime"
})

df["attrition"] = df["attrition"].map({"Yes": 1, "No": 0})

# create app
app = Dash(__name__)

app.layout = html.Div([
    html.H1("Simple People Analytics Dashboard"),
    dcc.Graph(id="bar_chart")
])

@app.callback(
    Output("bar_chart", "figure"),
    Input("bar_chart", "id")
)
def update(_):
    data = df.groupby("department", as_index=False)["attrition"].mean()
    fig = px.bar(data, x="department", y="attrition")
    return fig

if __name__ == "__main__":
    app.run(debug=True)