import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_option_menu import option_menu
from numerize.numerize import numerize 
from query import view_all_data

st.set_page_config(page_title="MMM Dashboard", page_icon="", layout="wide")
st.subheader("Marketing Mix Modeling Dashboard")
st.markdown("This dashboard provides insights into the performance of various marketing channels and their impact on sales. Use the sidebar to navigate through different sections.")

# fetch data  
result = view_all_data()
df = pd.DataFrame(result, columns=[
    'Policy', 'Expiry', 'Location', 'State', 'Region',
    'Investment', 'Construction', 'BusinessType', 
    'Earthquake', 'Flood', 'Rating', 'id'
])

# 🛠 Clean numeric columns
df["Investment"] = (
    df["Investment"]
    .astype(str)                      # ensure string
    .str.replace(",", "", regex=True) # remove commas
    .astype(float)                    # convert to float
)
df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")

# sidebar
st.sidebar.image("data/logo1.png", caption="Marketing Mix Modeling")

# switcher
st.sidebar.header("Please filter")
region = st.sidebar.multiselect(
    "Select the Region:",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

location = st.sidebar.multiselect(
    "Select the Location:",
    options=df["Location"].unique(),
    default=df["Location"].unique()
)

construction = st.sidebar.multiselect(
    "Select the Construction Type:",
    options=df["Construction"].unique(),
    default=df["Construction"].unique()
)

df_selection = df.query(
    "Region == @region & Location == @location & Construction == @construction"
)

def Home():
    with st.expander("Tabular"):
        showData = st.multiselect('Filter:', df_selection.columns, default=[])
        st.write(df_selection[showData])

        # compute top analytics
        total_investment = df_selection["Investment"].sum()
        investment_mode = df_selection["Investment"].mode()[0] if not df_selection["Investment"].mode().empty else 0
        investment_mean = df_selection["Investment"].mean()
        investment_median = df_selection["Investment"].median()
        rating = df_selection["Rating"].sum()

        total1, total2, total3, total4, total5 = st.columns(5, gap="large")
        with total1:
            st.info("Total Investment")
            st.metric(label="sum Ksh", value=f"Ksh {numerize(total_investment)}")
        with total2:
            st.info("Most Frequent")
            st.metric(label="mode Ksh", value=f"Ksh {numerize(investment_mode)}")
        with total3:
            st.info("Average Investment")
            st.metric(label="mean Ksh", value=f"Ksh {numerize(investment_mean)}")
        with total4:
            st.info("Central Investment")
            st.metric(label="median Ksh", value=f"Ksh {numerize(investment_median)}")
        with total5:
            st.info("Total Rating")
            st.metric(label="sum", value=f"{numerize(rating)}")
        st.markdown("---")

Home()
