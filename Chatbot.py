import random
import re
import time
import streamlit as st

# Set up the web page configuration
st.set_page_config(page_title="AI LogicBot", layout="centered")

# Custom CSS to style the app clean and modern
st.markdown(
    """
    <style>
    .stApp { background-color: #0f1117; color: #ffffff; }
    h1 { text-align: center; color: #4A90E2; }
    </style>
""",
    unsafe_allow_html=True,
)

st.title("AI Pattern-Matching Bot")
st.write("An intelligent agent running on pre-defined rules. Type below to begin!")

# Initialize chat history in session state so it doesn't erase on refresh
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! I am LogicBot. How can I assist you with your AI tasks today?",
        }
    ]

# The underlying regex logic engine
def chatbot_response(user_input):
    user_input = user_input.strip().lower()

    rules = {
        r"\b(hi|hello|hey|greetings)\b": [
            "Hello! How can I assist you with your AI tasks today?",
            "Hey there! Ready to optimize some workflows?",
            "Greetings! Built anything cool today?",
        ],
        r"how (are you|s it going)": [
            "I'm operating at peak efficiency, thank you!",
            "Running smooth! Just processing some logic loops. How are you?",
        ],
        r"(your name|who are you)": [
            "I am an intelligent agent built on deterministic rule matching.",
            "You can call me LogicBot. I'm currently running on Python pattern-matching rules.",
        ],
        r"\b(help|capabilities|what can you do)\b": [
            "I parse text patterns using regular expressions! Try asking about my name or capabilities.",
            "I can demonstrate token normalization and regex matching. Try typing 'who are you'.",
        ],
        r"\b(weather|temperature)\b": [
            "I don't have access to live weather APIs right now, but the local server room is currently optimal.",
            "No weather data available, but it's always a good day to write clean code.",
        ],
        r"\b(bye|end)\b": [
            "Goodbye! Have a great day.",
            "Adios! Have a wonderful day ahead.",
        ],
    }

    for pattern, responses in rules.items():
        if re.search(pattern, user_input):
            return random.choice(responses)

    return "Intent not recognized. (Type 'help' to view supported syntax patterns)."


# Display past chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if user_query := st.chat_input("Say something to LogicBot..."):
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(user_query)

    # Add user message to session history
    st.session_state.messages.append({"role": "user", "content": user_query})

    # Generate bot response
    response = chatbot_response(user_query)

    # Display assistant response with a simulated typing delay
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        # Simulate typing/thinking latency
        time.sleep(0.3)
        for chunk in response.split():
            full_response += chunk + " "
            time.sleep(0.04)
            # Add a blinking cursor effect during generation
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)

    # Add assistant response to session history
    st.session_state.messages.append({"role": "assistant", "content": response})