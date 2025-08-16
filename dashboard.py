import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import plotly.express as px

# ====== Load Data ======
df = pd.read_csv("processed_transactions.csv")

# Simulate a timestamp column if missing
if "timestamp" not in df.columns:
    start_date = datetime.now() - timedelta(days=len(df))
    df["timestamp"] = [start_date + timedelta(minutes=30 * i) for i in range(len(df))]

df["timestamp"] = pd.to_datetime(df["timestamp"])
df["date"] = df["timestamp"].dt.date

# ====== Page Config ======
st.set_page_config(page_title="Fraud Detection Dashboard", layout="wide")

# ====== CSS ======
st.markdown("""
<style>
body {
    background: #f2f6fc !important;
}
.main-content {
    max-width: 1000px;
    margin: auto;
    padding: 20px;
    background: linear-gradient(120deg, #fdfdfd 60%, #e3f2fd 100%);
    border-radius: 18px;
    box-shadow: 0 6px 24px rgba(0, 0, 0, 0.05);
}
.metric-cards {
    display: flex;
    gap: 20px;
    margin: 20px 0;
}
.card {
    flex: 1;
    padding: 20px 10px;
    border-radius: 14px;
    background: #ffffff;
    text-align: center;
    box-shadow: 0 3px 10px rgba(0,0,0,0.08);
}
.card-title {
    font-size: 18px;
    color: #666;
}
.card-value {
    font-size: 30px;
    font-weight: bold;
    color: #333;
}
</style>
<div class="main-content">
""", unsafe_allow_html=True)

# ====== Header ======
st.markdown("<h1 style='text-align:center;'>Real-Time Fraud Detection Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:gray;'>Visualizing and monitoring fraudulent vs. legitimate transactions.</p>", unsafe_allow_html=True)

# ====== Metric Cards ======
total_tx = len(df)
fraud_tx = df["is_fraud"].sum()
legit_tx = total_tx - fraud_tx

st.markdown(f"""
<div class="metric-cards">
  <div class="card"><div class="card-title">Total Transactions</div><div class="card-value">{total_tx}</div></div>
  <div class="card"><div class="card-title">Fraudulent</div><div class="card-value" style="color:#e53935;">{fraud_tx} ({(fraud_tx/total_tx)*100:.2f}%)</div></div>
  <div class="card"><div class="card-title">Legitimate</div><div class="card-value" style="color:#43a047;">{legit_tx}</div></div>
</div>
""", unsafe_allow_html=True)

# ====== Transaction Summary ======
summary = df.groupby(["date", "is_fraud"]).size().reset_index(name="count")
summary["type"] = summary["is_fraud"].map({0: "Legitimate", 1: "Fraudulent"})
summary["date"] = pd.to_datetime(summary["date"])
summary = summary.sort_values("date", ascending=False)

# ====== Side-by-side Charts ======
st.markdown("###  Transaction Insights")
col1, col2 = st.columns(2)

with col1:
    # ====== Overall Fraud vs Legitimate Total Count ======
    st.markdown("##### Overall Transaction Distribution (Count)")

    total_counts = pd.DataFrame({
        "Transaction Type": ["Legitimate", "Fraudulent"],
        "count": [legit_tx, fraud_tx]
    })

    fig_total_bar = px.bar(
        total_counts,
        x="Transaction Type",
        y="count",
        color="Transaction Type",
        color_discrete_map={"Legitimate": "#388E3C", "Fraudulent": "#C62828"},
        text="count",
        title="Total Transaction Count"
    )

    fig_total_bar.update_traces(
        textposition='outside',
        textfont=dict(color='black'),
        cliponaxis=False  # Prevent clipping of labels outside the plot area
    )
    fig_total_bar.update_layout(
        xaxis_title="Transaction Type",
        yaxis_title="Count",
        showlegend=False,
        plot_bgcolor="#ffffff",
        paper_bgcolor="#ffffff",
        height=360,
        font=dict(family="Segoe UI", size=14, color="#000000"),  # Force black text
        xaxis=dict(
            title_font=dict(size=16, color="#000000"),
            tickfont=dict(size=14, color="#000000")
        ),
        yaxis=dict(
            title_font=dict(size=16, color="#000000"),
            tickfont=dict(size=14, color="#000000")
        )
    )

    st.plotly_chart(fig_total_bar, use_container_width=True)


with col2:
    fig_pie = px.pie(
        names=["Legitimate", "Fraudulent"],
        values=[legit_tx, fraud_tx],
        hole=0.45,
        title="Overall Transaction Split",
        color_discrete_map={"Legitimate": "#AED581", "Fraudulent": "#FF8A65"}
    )
    fig_pie.update_traces(
        textinfo="percent+label",
        pull=[0, 0.06],
        marker=dict(line=dict(color="white", width=2))
    )
    st.plotly_chart(fig_pie, use_container_width=True)

# ====== Recent Transactions Viewer ======
st.markdown("###  Browse Transactions")
option = st.selectbox("Filter by Type", ["All", "Fraud Only", "Legitimate Only"])
if option == "Fraud Only":
    filtered_df = df[df["is_fraud"] == 1]
elif option == "Legitimate Only":
    filtered_df = df[df["is_fraud"] == 0]
else:
    filtered_df = df
st.dataframe(filtered_df.sort_values("timestamp", ascending=False).head(50), use_container_width=True)

# ====== Footer ======
st.markdown("""
<br>
<div style="text-align:center; color:gray;">
    Designed by <strong>Jace Lopes & Chetan Patil</strong> &nbsp;|&nbsp; © 2025
</div>
</div>
""", unsafe_allow_html=True)
