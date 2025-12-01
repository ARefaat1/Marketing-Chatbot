import streamlit as st
from langchain_core.messages import HumanMessage
# Import logic from the backend folder
from src.backend.llmengine import get_llm, get_system_prompt, get_api_key

def render_chat_screen():
    st.title("📢 Al-Mosawwaq Al-Zaki")
    st.caption("Your AI Marketing Consultant powered by Gemini")

    # # 1. Check for API Key
    # if not get_api_key() or "Paste_Your" in get_api_key():
    #     st.error("🚨 API Key missing! Please put your key in 'src/.env.txt'")
    #     st.stop()

    # 2. Initialize Chat History in Session State
    if "messages" not in st.session_state:
        st.session_state.messages = [get_system_prompt()]

    # 3. Display Chat Messages (Skipping the System Message)
    for message in st.session_state.messages:
        if isinstance(message, HumanMessage):
            with st.chat_message("user"):
                st.write(message.content)
        elif message.type == "ai":
            with st.chat_message("assistant"):
                st.write(message.content)

    # 4. Input Area & Response Logic
    prompt = st.chat_input("What do you want to market today?")

    if prompt:
        # A. Display User Message
        st.chat_message("user").write(prompt)
        
        # B. Add to history
        st.session_state.messages.append(HumanMessage(content=prompt))

        # C. Generate AI Response
        with st.chat_message("assistant"):
            llm = get_llm()
            if llm:
                with st.spinner("Writing creative copy... ✍️"):
                    response = llm.invoke(st.session_state.messages)
                    st.write(response.content)
                    
                    # D. Add AI response to history
                    st.session_state.messages.append(response)
            else:
                st.error("Error connecting to Gemini.")