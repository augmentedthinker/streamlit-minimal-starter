# streamlit_app.py
import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(page_title="Hello, Streamlit", layout="centered")

st.title("Hello, Streamlit 👋")
st.write("If you can see this online, congrats, you just deployed a Python app without touching a terminal.")

with st.sidebar:
    st.header("Tiny Controls")
    n = st.slider("Length of demo signal", min_value=10, max_value=200, value=50, step=10)
    noise = st.checkbox("Add a little noise", value=True)
    st.caption("This is a toy. It exists so you can confirm deploys work.")

x = np.linspace(0, 2*np.pi, n)
y = np.sin(x)
if noise:
    y = y + np.random.normal(0, 0.1, size=n)

df = pd.DataFrame({"x": x, "signal": y}).set_index("x")
st.line_chart(df, height=260, use_container_width=True)

st.success("It works. Tweak the slider and watch the chart update.")
st.caption("Next step later: add file upload and real habit graphs.")
