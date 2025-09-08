import streamlit as st

st.title("Widget")

st.button("Button")
st.button("Button", key="btn1")

if "slider" not in st.session_state:
    st.session_state.slider = 25

min_value = st.slider("value", 0, 100, 50)
slider_val = st.slider("Slider", min_value, 100, st.session_state.slider)


if "checkbox" not in st.session_state:
    st.session_state.checkbox = False
if "user_input" not in st.session_state:
    st.session_state.user_input = ""

def toggle_input():
    st.session_state.checkbox = not st.session_state.checkbox

st.checkbox("Checkbox", value=st.session_state.checkbox, on_change=toggle_input)

if st.session_state.checkbox:
    user_input = st.text_input("enter", value=st.session_state.user_input, key="text_input")
    st.session_state.user_input = user_input
else:
    user_input = st.session_state.user_input

st.write(f"user input: {user_input}")