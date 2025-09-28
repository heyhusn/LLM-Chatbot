import streamlit as st
from chat import ask_ollama

# Streamlit page setup
st.set_page_config(page_title="Offline Chatbot", page_icon="🤖", layout="centered")

st.title("🤖 Local Chatbot (Gemma3:1B with Ollama)")
st.write("This chatbot runs **100% offline** using Ollama + Gemma3:1B model.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Display previous messages
for role, text in st.session_state["messages"]:
    if role == "user":
        st.chat_message("user").write(text)
    else:
        st.chat_message("assistant").write(text)

# Input box
if prompt := st.chat_input("Ask me something..."):
    # Show user message
    st.session_state["messages"].append(("user", prompt))
    st.chat_message("user").write(prompt)

    # Get response from Ollama
    with st.spinner("Thinking..."):
        response = ask_ollama(prompt, model="gemma3:1b")

    # Show assistant message
    st.session_state["messages"].append(("assistant", response))
    st.chat_message("assistant").write(response)
