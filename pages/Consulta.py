import streamlit as st
import pandas as pd

dados = pd.read_csv('Cliente.csv')

st.title('Cliente Cadastrado')
st.divider()
dados