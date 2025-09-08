import streamlit as st
import pandas as pd
import os

# Data flow = streamlit is rerun from top to bottom

pressed1 = st.button("Press me 1!")
print("first", pressed1)

pressed2 = st.button("Press me 2!")
print("second", pressed2)
