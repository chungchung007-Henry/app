
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(layout="wide")
st.title("🛡️ 美股價值+動能篩選器 v2.0")

# Sidebar
st.sidebar.header("篩選參數")
pe_max = st.sidebar.slider("P/E ≤", 5, 20, 10)
near_low = st.sidebar.slider("52週低位內 %", 5, 20, 10)/100

# Demo data
@st.cache_data
def load_data():
    np.random.seed(42)
    n = 50
    tickers