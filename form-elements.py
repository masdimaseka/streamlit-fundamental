import streamlit as st
import pandas as pd

# Title
st.title("Form Elements Example")

with st.form(key='my_form'):

        #  Text Input
        st.subheader("Text Input")
        name = st.text_input("Enter your name", "Type here...")
        feedback = st.text_area("Enter your feedback")

        # Date and Time Input
        st.subheader("Date and Time Input")
        dob = st.date_input("Enter your date of birth")
        time = st.time_input("Enter a time")

        # Selectors
        st.subheader("Selectors")
        choice = st.radio("Choose an option", ("Option 1", "Option 2", "Option 3"))
        gender = st.selectbox("Select your gender", ['male', 'female'])
        slider_value = st.select_slider("Select a value",options=[1, 2, 3, 4, 5])
        slider = st.slider("Select a range of values", 0, 100, 0, 20)
        multi_select = st.multiselect("Select multiple options", ['A', 'B', 'C', 'D'])

        # Toggle and Checkbox
        st.subheader("Toggle and Checkbox")
        notifications = st.checkbox("Enable notifications")
        toggle_value = st.checkbox("Toggle option", value=True)

        # Submit Button
        submit_button = st.form_submit_button(label='Submit')

# outside the form
st.subheader("Form Submission Result")
if st.button("Click me"):
    st.write(f"Hello {name}!")

# Link button
st.subheader("Link Button")
st.link_button("Go to Streamlit", "https://streamlit.io", type="tertiary")