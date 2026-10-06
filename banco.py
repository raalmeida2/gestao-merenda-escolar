import streamlit as st
from supabase import create_client, Client

def obter_conexao():
    try:
        url = st.secrets["SUPABASE_URL"]
        key = st.secrets["SUPABASE_KEY"]
        return create_client(url, key)
    except FileNotFoundError:
        return None

supabase = obter_conexao()