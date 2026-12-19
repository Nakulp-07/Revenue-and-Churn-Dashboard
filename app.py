"""Streamlit host for the dashboard built from the bundled practice data."""
import streamlit as st
from model import render
st.set_page_config(page_title="Zephyrlink Fibre | Revenue and retention",layout="wide")
@st.cache_data
def dashboard():
    return render()
st.iframe(dashboard(),height='content',alt='Zephyrlink Fibre revenue and retention dashboard')
