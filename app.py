from dash import Dash, html, dcc, Input, Output
import plotly.express as px
import pandas as pd

df = pd.read_csv("df_dash.csv")
df["Date"] = pd.to_datetime(df["Date"])

app = Dash(__name__)

app.layout = html.Div([
    html.H1("Walmart Sales & Strategy Dashboard"),

    html.Div([
        html.Label("Store"),
        dcc.Dropdown(
            id="store-dropdown",
            options=[{"label": f"Store {s}", "value": int(s)} for s in sorted(df["Store"].unique())],
            value=int(df["Store"].min())
        ),

        html.Label("Department"),
        dcc.Dropdown(
            id="dept-dropdown",
            options=[{"label": f"Dept {d}", "value": int(d)} for d in sorted(df["Dept"].unique())] if "Dept" in df.columns else [],
            value=int(df["Dept"].min()) if "Dept" in df.columns else None
        ),
    ], style={"width": "40%", "display": "inline-block"}),

    dcc.Graph(id="time-series-graph"),
    dcc.Graph(id="holiday-graph"),

    html.H3("Inventory Recommendation Summary"),
    html.Div(id="inventory-summary"),

    html.H3("AI Assistant (text-only demo)"),
    dcc.Input(
        id="query-input",
        type="text",
        placeholder="Ask about inventory or demand...",
        style={"width": "80%"}
    ),
    html.Div(id="assistant-output", style={"marginTop": "10px", "fontWeight": "bold"})
])

@app.callback(
    [Output("time-series-graph", "figure"),
     Output("holiday-graph", "figure"),
     Output("inventory-summary", "children")],
    [Input("store-dropdown", "value"),
     Input("dept-dropdown", "value")]
)
def update_graphs(store_id, dept_id):
    if "Dept" in df.columns and dept_id is not None:
        dff = df[(df["Store"] == store_id) & (df["Dept"] == dept_id)].copy()
        title_suffix = f"Store {store_id}, Dept {dept_id}"
    else:
        dff = df[df["Store"] == store_id].copy()
        title_suffix = f"Store {store_id}"

    if "Predicted_Sales" in dff.columns:
        fig1 = px.line(
            dff,
            x="Date",
            y=["Weekly_Sales", "Predicted_Sales"],
            title=f"Weekly Sales - {title_suffix}"
        )
    else:
        fig1 = px.line(dff, x="Date", y="Weekly_Sales", title=f"Weekly Sales - {title_suffix}")

    if "IsHoliday" in dff.columns:
        holiday_grp = dff.groupby("IsHoliday")["Weekly_Sales"].mean().reset_index()
        holiday_grp["IsHoliday"] = holiday_grp["IsHoliday"].map({0: "Non-holiday", 1: "Holiday"})
        fig2 = px.bar(holiday_grp, x="IsHoliday", y="Weekly_Sales",
                      title=f"Holiday vs Non-holiday - {title_suffix}")
    else:
        fig2 = px.bar(title="No IsHoliday column available")

    if "Inventory_Action" in dff.columns:
        action_counts = dff["Inventory_Action"].value_counts().to_dict()
        summary = " | ".join(f"{a}: {c} weeks" for a, c in action_counts.items())
        inv_text = f"Inventory recommendations for {title_suffix}: {summary}"
    else:
        inv_text = "Inventory recommendations are not available."

    return fig1, fig2, inv_text

def simple_text_assistant(query):
    if not query:
        return ""
    q = query.lower()
    if "inventory" in q or "stock" in q:
        return ("The model recommends more inventory when predicted sales are above the historical average, "
                "and normal stock otherwise. Use the dashboard filters to see these flags.")
    if "holiday" in q:
        return ("Holiday weeks usually show higher demand. Use the holiday chart to plan promotions and inventory.")
    if "strategy" in q:
        return ("Identify high-performing stores and departments in the dashboard and prioritize promotions and "
                "inventory there; treat low performers as candidates for targeted campaigns or optimization.")
    return "Ask about 'inventory', 'holiday', or 'strategy' for guidance."

@app.callback(
    Output("assistant-output", "children"),
    Input("query-input", "value")
)
def respond_to_query(query):
    return simple_text_assistant(query)

if __name__ == "__main__":
    app.run(debug=True)