import streamlit as st
import time
import random

st.set_page_config(page_title="Local Weather Bot")
st.title("My Local Chatbot")


if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.title("Bot Controls")
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

knowledge = {
    "weather": { 
        "keywords": ["weather","today", "forecast","outside", "tomorrow"],
        "threshold" : 2,
        "responses": [
            "The local forecast says it's about 28°C and sunny. Perfect day for a walk!",
            "Expect clear skies and a light breeze today. Temperature is around 28°C."
        ]
    },
    "umbrella": { 
        "keywords": ["umbrella","rain", "take","wet","carry", "cloudy"],
        "threshold" : 2,
        "responses": [
            "No need for an umbrella, the sky is clear today.",
            "I checked the local sky—no rain clouds in sight. Leave the umbrella at home!"
        ]
    },
    "hot" : {
        "keywords": ["hot", "temperature", "heat", "warm", "sun", "degree"],
        "threshold" : 1,
        "responses": [
            "Yes, it's quite warm today! Make sure to stay hydrated.",
            "It is definitely feeling like summer. Don't forget your sunscreen!"
        ]
    }
}

if prompt := st.chat_input("Say something..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    user_text = prompt.lower()
    match = None
    highest_score = 0

    for _, data in knowledge.items():
        score = 0
        for word in data["keywords"]:
            if word in user_text:
                score += 1
                

        if score >= data["threshold"] and score > highest_score:
            highest_score = score 
            match = random.choice(data["responses"])

    if not match:
        fallbacks = [
            "I'm not quite sure I follow. Could you ask about the weather or if you need an umbrella?",
            "I'm still learning! Try asking me about the temperature or the forecast.",
            "I didn't catch that. I'm specialized in local weather and umbrella advice!"
        ]
        assistant_response = random.choice(fallbacks)
    else:
        assistant_response = match

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        with st.spinner("Thinking..."):
            time.sleep(random.uniform(0.5, 1.2))
            
        for chunk in assistant_response.split():
            full_response += chunk + " "
            time.sleep(0.06)
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
    
    st.session_state.messages.append({"role": "assistant", "content": assistant_response})
