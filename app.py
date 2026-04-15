import streamlit as st
import os
from main import load_data, compute_metrics

st.set_page_config(page_title="Users Dashboard", layout="wide")

st.title("👤 Users Analysis Dashboard")

dataset = st.selectbox("Dataset", ["DATA1", "DATA2", "DATA3"])

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(BASE_DIR, "data", dataset)

df = load_data(path)
m = compute_metrics(df)

c1, c2, c3 = st.columns(3)

c1.metric("Unique Users", m["unique_users"])
c2.metric("User Clusters", m["clusters_count"])
c3.metric("Largest Cluster Size", len(m["largest_cluster"]))

st.subheader("Top User IDs (merged aliases)")
st.write(m["top_user_ids"])

st.subheader("Largest Cluster Example")
st.write(m["largest_cluster"])