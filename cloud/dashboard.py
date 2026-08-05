import streamlit as st
import sqlite3
import pandas as pd
st.markdown("""
    <style>
    .stApp {
        background-color: #0f172a;
        color: white;
    }

    h1, h2, h3, h4, h5, h6, p, div {
        color: white !important;
    }

    .stDataFrame {
        background-color: #1e293b;
    }

    </style>
""", unsafe_allow_html=True)

DB_PATH = "cloud/cloud_predictions.db"

st.set_page_config(page_title="Lung Cancer Cloud Dashboard", layout="wide")

st.title("🫁 Lung Cancer Prediction Cloud Dashboard")
st.write("This dashboard shows predictions received from Edge devices via MQTT.")

# Connect DB
conn = sqlite3.connect(DB_PATH)
query = "SELECT * FROM predictions ORDER BY id DESC"
df = pd.read_sql_query(query, conn)
conn.close()

st.subheader("📌 Latest Predictions")

if df.empty:
    st.warning("No predictions found in database yet.")
else:
    st.dataframe(df, use_container_width=True)

    st.subheader("📊 Prediction Count")
    count_df = df["result"].value_counts().reset_index()
    count_df.columns = ["Result", "Count"]

    st.bar_chart(count_df.set_index("Result"))

    st.subheader("📈 Confidence Trend")
    st.line_chart(df[["confidence"]])

st.success("Dashboard Loaded Successfully ✅")
