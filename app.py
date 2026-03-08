import streamlit as st
import pandas as pd
import plotly.express as px

from risk_score import calculate_ethics_score
from report_generator import generate_report


st.set_page_config(
    page_title="Responsible AI Dataset Auditor",
    layout="wide"
)

st.title("Responsible AI Dataset Auditor")

st.markdown("Analyze dataset fairness, detect bias, and generate ethical AI audit reports.")

uploaded_file = st.file_uploader("Upload Dataset (CSV)", type=["csv"])

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    df.columns = df.columns.str.replace('.', '_', regex=False)

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    col1, col2, col3 = st.columns(3)

    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Features", len(df.columns))

    st.divider()

    st.subheader("Class Distribution")

    if "income" in df.columns:

        dist = df["income"].value_counts().reset_index()
        dist.columns = ["income", "count"]

        fig = px.pie(
            dist,
            values="count",
            names="income",
            title="Income Class Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    col1, col2 = st.columns(2)

    if "sex" in df.columns:

        gender = pd.crosstab(df["sex"], df["income"], normalize="index") * 100
        gender = gender.reset_index()

        fig = px.bar(
            gender,
            x="sex",
            y=">50K",
            title="High Income Rate by Gender"
        )

        col1.plotly_chart(fig, use_container_width=True)

    if "race" in df.columns:

        race = pd.crosstab(df["race"], df["income"], normalize="index") * 100
        race = race.reset_index()

        fig = px.bar(
            race,
            x="race",
            y=">50K",
            title="High Income Rate by Race"
        )

        col2.plotly_chart(fig, use_container_width=True)

    st.divider()

    if "age" in df.columns:

        df["age_group"] = pd.cut(
            df["age"],
            bins=[0,25,40,60,100],
            labels=["Young","Adult","Senior","Old"]
        )

        age = pd.crosstab(df["age_group"], df["income"], normalize="index") * 100
        age = age.reset_index()

        fig = px.bar(
            age,
            x="age_group",
            y=">50K",
            title="High Income Rate by Age Group"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    score, g, r, a = calculate_ethics_score(df)

    st.subheader("Ethical Risk Score")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Gender Bias", round(g,2))
    col2.metric("Race Bias", round(r,2))
    col3.metric("Age Bias", round(a,2))
    col4.metric("Ethical Score", score)

    st.progress(score/100)

    st.divider()

    st.subheader("Responsible AI Audit Report")

    report = generate_report(df)

    st.code(report)

    st.download_button(
        "Download Audit Report",
        report,
        "audit_report.txt"
    )