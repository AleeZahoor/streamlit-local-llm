import streamlit as st
import requests

# ------------------ PAGE SETUP ------------------
st.set_page_config(page_title="Local LLM Chat", layout="wide")
st.title("🤖 Local LLM Chat using Ollama")

# ------------------ SESSION STATE ------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ------------------ RESET BUTTON ------------------
if st.button("🔄 Reset Chat"):
    st.session_state.messages = []
    st.experimental_rerun()

# ------------------ USER INPUT ------------------
user_input = st.text_input("Type your question:")

# ------------------ OLLAMA FUNCTION ------------------
def get_response(prompt):
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "phi",      # 🔴 CHANGE ONLY IF NEEDED (check with `ollama list`)
        "prompt": prompt,
        "stream": False
    }

    try:
        res = requests.post(url, json=payload)
        data = res.json()

        if "response" in data:
            return data["response"]
        elif "error" in data:
            return f"❌ Ollama Error: {data['error']}"
        else:
            return "❌ No response from model"

    except Exception as e:
        return f"❌ Connection Error: {e}"

# ------------------ PROCESS INPUT ------------------
if user_input:
    st.session_state.messages.append(("You", user_input))

    with st.spinner("Thinking..."):
        reply = get_response(user_input)

    st.session_state.messages.append(("LLM", reply))

# ------------------ DISPLAY CHAT ------------------
st.subheader("Conversation History")

for sender, message in st.session_state.messages:
    if sender == "You":
        st.markdown(f"**🧑 You:** {message}")
    else:
        st.markdown(f"**🤖 LLM:** {message}")



