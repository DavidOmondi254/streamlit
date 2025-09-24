import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_option_menu import option_menu
from numerize.numerize import numerize 
from query import view_all_data

st.set_page_config(page_title="MMM Dashboard",page_icon="", layout="wide")
st.subheader("Marketing Mix Modeling Dashboard")
st.markdown("This dashboard provides insights into the performance of various marketing channels and their impact on sales. Use the sidebar to navigate through different sections.")
  
result=view_all_data()
df=pd.DataFrame(result, columns=['Policy', 'Expiry', 'Location', 'State', 'Region', 'Investment', 'Construction', 'BusinessType', 'Earthquake', 'Flood', 'Rating', 'id'])

st.dataframe(df)