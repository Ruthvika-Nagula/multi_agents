import streamlit as st
import time
from agents import MasterAgent
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Get the API key from the environment variables
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

if not WEATHER_API_KEY:
    st.error("API key not found. Please create a .env file and add your key.")
    st.stop()

def main():
    st.set_page_config(page_title="Multi-Agent Conversational Web App")
    st.title("Multi-Agent Conversational Web App")
    
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    if "master_agent" not in st.session_state:
        st.session_state.master_agent = MasterAgent(WEATHER_API_KEY)
    
    with st.sidebar:
        if st.button("Clear Chat"):
            st.session_state.messages = []
            # This is the line to fix
            st.rerun()
            
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("How can I help you?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        master_agent = st.session_state.master_agent
        
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                time.sleep(1)
                response = master_agent.perform_task(prompt)
                st.markdown(response)

        st.session_state.messages.append({"role": "assistant", "content": response})

if __name__ == "__main__":
    main()