import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

st.set_page_config(page_title="Auto Dashboard", layout="wide")

st.title("📊 AI Powered Data Dashboard")

# Upload dataset
uploaded_file = st.file_uploader("Upload your dataset (CSV)", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    # Basic Info
    st.subheader("Dataset Information")
    st.write(df.describe())

    # Select columns
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
    categorical_cols = df.select_dtypes(include=['object']).columns

    # Sidebar filters
    st.sidebar.header("Filters")

    selected_col = st.sidebar.selectbox("Select Column for Analysis", df.columns)

    # Plot 1: Histogram
    st.subheader("Distribution Plot")
    fig1 = px.histogram(df, x=selected_col, color_discrete_sequence=['blue'])
    st.plotly_chart(fig1, use_container_width=True)

    # Plot 2: Correlation Heatmap
    if len(numeric_cols) > 1:
        st.subheader("Correlation Heatmap")
        corr = df[numeric_cols].corr()

        fig2, ax = plt.subplots()
        sns.heatmap(corr, annot=True, cmap='coolwarm', ax=ax)
        st.pyplot(fig2)

    # Plot 3: Scatter Plot
    if len(numeric_cols) > 1:
        st.subheader("Scatter Plot")
        x_axis = st.selectbox("X-axis", numeric_cols)
        y_axis = st.selectbox("Y-axis", numeric_cols)

        fig3 = px.scatter(df, x=x_axis, y=y_axis, color=x_axis)
        st.plotly_chart(fig3, use_container_width=True)

    # Plot 4: Bar Chart
    if len(categorical_cols) > 0:
      st.subheader("Bar Chart")
      cat_col = st.selectbox("Category Column", categorical_cols)

      temp_df = df[cat_col].value_counts().reset_index()
      temp_df.columns = [cat_col, "count"]

      fig4 = px.bar(temp_df, x=cat_col, y="count", color=cat_col)
      st.plotly_chart(fig4, use_container_width=True)
      
      
    # Download processed data
      st.subheader("Download Dataset")
      st.download_button("Download CSV", df.to_csv(index=False), "processed_data.csv")

else:
    st.info("Please upload a CSV file to generate dashboard.")