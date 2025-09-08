import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
import numpy as np

# Generate sample data
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=["a", "b", "c"]
)

# Area Chart Section
st.subheader("Area Chart")
st.area_chart(chart_data)

# Bar Chart Section
st.subheader("Bar Chart")
st.bar_chart(chart_data)

# Line Chart Section
st.subheader("Line Chart")
st.line_chart(chart_data)

# Scatter Chart Section
st.subheader("Scatter Chart")
scatter_data = pd.DataFrame(
    {
        "x": np.random.randn(100),
        "y": np.random.randn(100),
    }
)
st.scatter_chart(scatter_data)

# Map Section (displaying random points around a location)
st.subheader("Map")
map_data = pd.DataFrame(
    np.random.randn(1000, 2) / [50, 50] + [37.76, -122.4],
    columns=["lat", "lon"]
)
st.map(map_data)

# Pyplot Section
st.subheader("Pyplot")
fig, ax= plt.subplots()
ax.plot(chart_data["a"], label='a')
ax.plot(chart_data["b"], label='b')
ax.plot(chart_data["c"], label='c')
ax.set_title('Sample Pyplot')
ax.legend()
st.pyplot(fig)