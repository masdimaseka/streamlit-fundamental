import streamlit as st
import pandas as pd
from datetime import datetime

st.title("Simple Form Example")

col1_form, col2_form = st.columns(2, gap="large")

# with form, the values will be printed only when the submit button is pressed
with col1_form:
    st.subheader("with form")
    with st.form(key='my_form'):
        name1 = st.text_input("Enter your name")
        age1 = st.number_input("Enter your age", min_value=0, max_value=120, step=1)

        submit_button = st.form_submit_button(label='Submit')

# without form, the values will be printed immediately when changed
with col2_form:
    st.subheader("without form")
    name2 = st.text_input("Enter your name")
    age2 = st.number_input("Enter your age", min_value=0, max_value=120, step=1)


st.subheader("Print Form")

col1_result, col2_result = st.columns(2, gap="large")

with col1_result:
    st.write(f"Name: {name1}, Age: {age1}")
with col2_result:
    st.write(f"Name1: {name2}, Age1: {age2}")   


st.divider()

# Handling form submission

st.subheader("Handle Form Submission")

form_values = {
    "name": None,
    "age": None,
    "gender": None,
    "date_of_birth": None
}

minv_date = datetime(1990,1,1)
maxv_date = datetime.now()

with st.form(key='my_form_2', clear_on_submit=True):
    form_values["name"] = st.text_input("Enter your name")
    form_values["age"] = st.number_input("Enter your age", min_value=0, max_value=120, step=1)
    form_values["gender"] = st.selectbox("Select", options=["male", "female"])
    form_values["date_of_birth"] = st.date_input("Select your date of birth", min_value=minv_date, max_value=maxv_date, value=maxv_date)

    submit_button = st.form_submit_button(label='Submit')
    if submit_button:
        if not all(form_values.values()):
            st.error("Please fill in all fields.")
        else:
            st.toast("Form submitted successfully!", icon="✅", duration=3)
            st.write("### Information Submitted:")
            for key, value in form_values.items():
                st.write(f"- {key}: {value}")