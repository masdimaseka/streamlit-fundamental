import streamlit as st

st.set_page_config(
    page_title="Streamlit fundamental", 
    page_icon="✨", 
    layout="wide", 
    initial_sidebar_state="collapsed", 
    menu_items=None
)

pages = {
            "Home": [st.Page("home.py", title="home", default=True)],
            "Docs": [
                st.Page("write.py", title="write"),
                st.Page("text.py", title="text"),
                st.Page("image.py", title="image"),
                st.Page("data-flow.py", title="data-flow"),
                st.Page("dataframe.py", title="dataframe"),
                st.Page("chart.py", title="chart"),
                st.Page("form-elements.py", title="form-elements"),
                st.Page("form-example.py", title="form-example"),
                st.Page("session.py", title="session"),
                st.Page("callback.py", title="callback"),
                st.Page("layout.py", title="layout"),
                st.Page("widget.py", title="widget"),
                st.Page("caching.py", title="caching"),
                st.Page("rerun.py", title="rerun"),
                st.Page("fragments.py", title="fragments"),
            ],
        }

pg = st.navigation(pages)
pg.run()