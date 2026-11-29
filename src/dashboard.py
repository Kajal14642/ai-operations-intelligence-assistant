import streamlit as st
import plotly.express as px
import pandas as pd
import sqlite3
from io import BytesIO
from src.analytics import build_business_kpis
st.set_page_config(
    page_title="Operations Intelligence",
    layout="wide"
)

st.title("AI Operations Intelligence Assistant")
st.write("Welcome to your Operations Dashboard!")

# Connect to our SQLite database
connection = sqlite3.connect("database/operations.db")

# Fetch records from both database tables
clean_data = pd.read_sql_query(
    "SELECT * FROM clean_records",
    connection
)
# Month filter
available_months = sorted(clean_data["month"].dropna().unique())

selected_month = st.selectbox(
    "Select Month",
    ["All Months"] + available_months
)

if selected_month != "All Months":
    clean_data = clean_data[
        clean_data["month"] == selected_month
    ]
exception_data = pd.read_sql_query(
    "SELECT * FROM exception_records",
    connection
)

connection.close()

# Display record counts
st.subheader("Data Quality Overview")

col1, col2 = st.columns(2)

col1.metric("Clean Records", len(clean_data))
col2.metric("Exception Records", len(exception_data))
# Calculate business performance KPIs
business_kpis = build_business_kpis(clean_data)
# Monthly revenue vs target analysis
monthly_performance = clean_data.groupby(
    "month",
    as_index=False
)[["revenue_lakh", "target_lakh"]].sum()

# Create the comparison chart
fig = px.bar(
    monthly_performance,
    x="month",
    y=["revenue_lakh", "target_lakh"],
    barmode="group",
    title="Monthly Revenue vs Target"
)

# Display the chart
st.plotly_chart(fig, width="stretch")
# Display business performance KPIs
st.subheader("Business Performance")

col3, col4, col5, col6 = st.columns(4)

col3.metric(
    "Total Revenue",
    f"₹{business_kpis['total_revenue_lakh']} Lakh"
)

col4.metric(
    "Total Target",
    f"₹{business_kpis['total_target_lakh']} Lakh"
)

col5.metric(
    "Target Achievement",
    f"{business_kpis['target_achievement_percent']}%"
)

col6.metric(
    "Total Onboarding",
    business_kpis["total_onboarding"]
)
# Display clean records
st.subheader("Clean Records")
st.dataframe(clean_data, use_container_width=True)

# Display exception records
st.subheader("Exception Records")
st.dataframe(exception_data, use_container_width=True)

# Download Excel Report
st.subheader("Download Reports")

excel_file = BytesIO()

kpi_data = pd.DataFrame(
    list(business_kpis.items()),
    columns=["KPI", "Value"]
)

with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
    clean_data.to_excel(writer, sheet_name="Clean Records", index=False)
    exception_data.to_excel(writer, sheet_name="Exception Report", index=False)
    kpi_data.to_excel(writer, sheet_name="KPI Summary", index=False)

st.download_button(
    label="Download Excel Report",
    data=excel_file.getvalue(),
    file_name="Operations_Intelligence_Report.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)
