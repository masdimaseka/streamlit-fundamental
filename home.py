import streamlit as st

st.html(
    "<h1 style='text-align: center; font-size: 50px; color: #1AB3F4;'>"
    "Streamlit Fundamental"
    "</h1>"
)

with st.container( horizontal=True , horizontal_alignment="center", ):
    st.image("https://www.dataquest.io/wp-content/uploads/2024/02/Why-Should-You-Learn-Streamlit-in-2024.png.webp", width=500)