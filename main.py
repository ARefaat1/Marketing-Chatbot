import streamlit as st
# Import the function that draws the screen
from src.frontend.chatscreen import render_chat_screen

# Configure the page tab (Must be the first Streamlit command)
st.set_page_config(
    page_title="Marketing Bot",
    page_icon="🚀",
    layout="centered"
)

if __name__ == "__main__":
    # Run the app
    render_chat_screen()    