import streamlit as st
import pandas as pd

st.title("Student Records")

uploaded_file = st.file_uploader("Upload a CSV File", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.success("File Uploaded Successfully!")
    st.dataframe(df)

    st.write("Number of Rows:", df.shape[0])
    st.write("Number of Columns:", df.shape[1])