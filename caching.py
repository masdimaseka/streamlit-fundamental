import streamlit as st
import time

@st.cache_data(ttl=60) # Cache the result for 60 seconds
def fetch_data():
    time.sleep()
