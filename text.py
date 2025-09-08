import streamlit as st
import pandas as pd
import os

# text elements

st.title("This is a title")
st.header("This is a header")
st.subheader("This is a subheader")
st.caption("This is a caption")
st.text("This is a text")
st.markdown("This is a __markdown__")
st.latex(r"E=mc^2")

code = """
def hello():
    print("Hello, World!")
"""

st.code(code, language="python")
st.json({"name": "Dimas", "age": 20})

st.divider()