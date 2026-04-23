import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Excel Dashboard", layout="wide")

st.title("📊 Excel Dashboard App")

# Upload file
uploaded_file = st.file_uploader("Upload Excel file", type=["xlsx"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)
    
    st.subheader("Data Preview")
    st.dataframe(df)

    # Select columns
    numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
    all_cols = df.columns.tolist()

    col1, col2 = st.columns(2)

    with col1:
        x_axis = st.selectbox("Select X-axis", all_cols)
    with col2:
        y_axis = st.selectbox("Select Y-axis (numeric)", numeric_cols)

    chart_type = st.selectbox("Select Chart Type", ["Line", "Bar", "Histogram"])

    st.subheader("Chart")

    fig, ax = plt.subplots()

    if chart_type == "Line":
        ax.plot(df[x_axis], df[y_axis])
    elif chart_type == "Bar":
        ax.bar(df[x_axis], df[y_axis])
    elif chart_type == "Histogram":
        ax.hist(df[y_axis])

    ax.set_xlabel(x_axis)
    ax.set_ylabel(y_axis)

    st.pyplot(fig)

    st.subheader("Summary Statistics")
    st.write(df.describe())

else:
    st.info("Please upload an Excel file to get started.")

# Run with: streamlit run app.py
