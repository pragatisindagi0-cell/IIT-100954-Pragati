
import streamlit as st
import pandas as pd
from pandasql import sqldf

# Page title
st.title("CSV SQL Query Executor")

# Upload CSV file
file = st.file_uploader("Upload CSV File", type=["csv"])

if file is not None:

    # Read CSV into DataFrame
    df = pd.read_csv(file)

    st.subheader("Uploaded CSV Data")
    st.dataframe(df)

    # Enter SQL Query
    query = st.text_area(
        "Enter SQL Query",
        "SELECT * FROM df"
    )

    # Execute query
    if st.button("Execute Query"):

        try:
            result = sqldf(query, {"df": df})

            st.subheader("Query Result")
            st.dataframe(result)

        except Exception as e:
            st.error(f"Error: {e}")
