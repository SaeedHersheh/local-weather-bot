This is a Python-based chatbot I built using Streamlit. It doesn't use any expensive APIs or LLMs—instead, it uses a custom keyword-scoring system to figure out what the user is asking about.

## How it Works

The bot uses a "Highest Score" logic to determine the best response:
1. **Keyword Matching:** It looks at the user's input and checks it against a dictionary of keywords for different topics (Weather, Rain, Heat).
2. **Thresholds:** Each topic has a minimum "score" it needs to reach before the bot considers it a match. This prevents the bot from giving random answers.
3. **Winner Selection:** If multiple topics match, the bot keeps track of the highest score and only picks the best one. 
4. **Memory:** I used `st.session_state` so the chat history doesn't disappear every time the user sends a message.
