import streamlit as st

def display_chat(history):
    for message in history:
        if message["role"] == "user":
            with st.chat_message("🧑"):
                st.markdown(message["content"])
        elif message["role"] == "assistant":
            with st.chat_message("🧠"):
                st.markdown(message["content"])
                
