import streamlit as st

st.title("Layout")

# Sidebar
st.sidebar.title("Sidebar title")
st.sidebar.write("This is the sidebar content.")
st.sidebar.button("Sidebar Button")
st.sidebar.checkbox("Sidebar Checkbox")

# Tabs
tab1, tab2 = st.tabs(["Tab 1", "Tab 2"])

with tab1:
    st.header("Content in Tab 1")
    st.write("This is some content in the first tab.")
    st.button("Button in Tab 1")
with tab2:
    st.header("Content in Tab 2")
    st.write("This is some content in the second tab.")
    st.checkbox("Checkbox in Tab 2")

# Columns
col1, col2 = st.columns([3,1], gap="medium")
with col1:
    st.header("Column 1")
    st.write("This is some content in the first column.")
    st.button("Button in Column 1")
with col2:
    st.header("Column 2")
    st.write("This is some content in the second column.")
    st.checkbox("Checkbox in Column 2")

# Containers
with st.container(border=True):
    st.header("Container")
    st.write("This is some content inside a container.")
    st.button("Button in Container")
    st.checkbox("Checkbox in Container")

# Empty space
placeholder = st.empty()
placeholder.text("This is some text in an empty space.")

if st.button("update placeholder"):
    placeholder.write("The content has been updated!")

# Expander
with st.expander("Click to expand"):
    st.write("This is some content inside an expander.")
    st.button("Button in Expander")
    st.checkbox("Checkbox in Expander")

# Tooltips
st.button("Hover over me", help="This is a tooltip for the button.")