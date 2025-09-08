import streamlit as st

if "increment" not in st.session_state:
    st.session_state.increment = 0

if st.button("Increment"):
    st.session_state.increment += 1
    st.write(f"Incremented to {st.session_state.increment}")

if st.button("Reset"):
    st.session_state.increment = 0
    st.write("Reset to 0")

st.write(f"Current value: {st.session_state.increment}")