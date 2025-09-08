import streamlit as st
import time

@st.cache_data(ttl=60) # Cache the result for 60 seconds
def fetch_data():
    time.sleep(3)
    return {"data": "This is some cached data!"}

st.write("Fetching data...")
data = fetch_data()
st.write(data)

@st.cache_resource
def get_heavy_resource():
    st.write("🔄 Inisialisasi resource berat...")
    time.sleep(3)  # simulasi resource yang butuh waktu lama
    return {"model": "DummyModel", "status": "loaded"}

# Contoh cache untuk data
@st.cache_data
def load_data():
    st.write("📥 Load data dari sumber...")
    time.sleep(2)  # simulasi loading data lama
    return {"users": ["Alice", "Bob", "Charlie"]}

st.title("Demo Caching di Streamlit")

# Panggil resource
resource = get_heavy_resource()
st.success(f"Resource: {resource}")

# Panggil data
data = load_data()
st.success(f"Data: {data}")