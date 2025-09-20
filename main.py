
import streamlit as st
from speech_to_text import record_audio, transcribe_with_groq
from user_questions import user_question
from text_to_speech import text_to_speech_with_gtts

st.sidebar.title("Configuration")
# Groq api key input
API_BASE = st.sidebar.text_input("Enter your **Groq Api Key** here", type="password")
# File path to save user audio
audio_filepath = "user_audio_question.mp3"

# def process_audio_and_chat(chat_history):
def process_audio_and_chat(chat_history):
    """Capture audio, transcribe, query AI, and return updated chat history"""
    
    # function to record audio and save as mp3
    record_audio(file_path=audio_filepath)
    # transcribe audio to text
    user_input = transcribe_with_groq(audio_filepath, api_key=API_BASE)
    # generate AI response
    response = user_question(user_query=user_input, api_key=API_BASE)
    # Convert AI response to speech and play it
    text_to_speech_with_gtts(input_text=response, output_filepath="ai_audio_answer.mp3")
    

    chat_history.append((user_input, response))
    return chat_history, False

# Streamlit page configuration
st.set_page_config(page_title="Barai – Your Voice AI Assistant", layout="wide")
# Page title
# ✅ Add sticky custom footer
st.markdown(
    """
    <style>
    #MainMenu {visibility: hidden;} /* Hide hamburger menu */
    header {visibility: hidden;}    /* Hide Streamlit header */
    footer {visibility: hidden;}    /* Hide default footer */

    /* Custom sticky footer */
    .custom-footer {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background-color: white;
        text-align: center;
        padding: 10px;
        font-size: 14px;
        color: gray;
        border-top: 1px solid #ddd;
        z-index: 9999;
    }
    </style>

    <div class="custom-footer">
        © 2025 Barai – Built with ❤️ by <b>M-Ashraf-Barai</b>
    </div>
    """,
    unsafe_allow_html=True
)


st.markdown(
    "<h1 style='color: orange; text-align: center; font-size: 3em;'>👩  Barai – Urdu Voice AI Assistant</h1>",
    unsafe_allow_html=True
)
# Initialize chat history in session state

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Chat display
chat_container = st.container()
# Display chat messages
for user_msg, bot_msg in st.session_state.chat_history:
    
     st.markdown(
            f"""
            <div style='text-align: center; margin: 15px 0;'>
                <div style='background: #d0ebff; display: inline-block; 
                            padding: 12px 18px; border-radius: 12px; 
                            margin-bottom: 8px; max-width: 70%;'>
                    <b>🤵 You:</b> {user_msg}
                </div><br>
                <div style='background: #ffe0b3; display: inline-block; 
                            padding: 12px 18px; border-radius: 12px; 
                            max-width: 70%;'>
                    <b>👩 Barai:</b> {bot_msg}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
     
# Clear chat
if st.button("🧹 Clear Chat"):
    st.session_state.chat_history = []
    st.rerun()


st.markdown(
    """
    <style>
    div[data-testid="stButton"][data-testid="floating_speak"] {
        position: fixed;
        bottom: 20px;
        right: 20px;
        z-index: 9999;
    }
    div[data-testid="stButton"][data-testid="floating_speak"] button {
        background: orange;
        color: white;
        font-weight: bold;
        padding: 14px 22px;
        border-radius: 12px;
        border: none;
        cursor: pointer;
        box-shadow: 0 4px 8px rgba(0,0,0,0.3);
        font-size: 16px;
    }
    div[data-testid="stButton"][data-testid="floating_speak"] button:hover {
        background: darkorange;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# WITHOUT LOADER
# if API_BASE and st.button("🎤 Speak Now", key="floating_speak"):
#     
#      st.session_state.chat_history, stop = process_audio_and_chat(
#         st.session_state.chat_history, 
#     )
        
       
   
    
#     if stop:
#         st.stop()
#     st.rerun()

# WITH LOADER
if API_BASE and st.button("🎤 Speak Now", key="floating_speak"):
    # show spinner while recording & transcribing
    with st.spinner("🎙️ Listening..."):
        record_audio(file_path=audio_filepath)   # blocks until you stop speaking

    # once recording finishes, spinner disappears automatically
    with st.spinner("🔎 Transcribing your speech..."):
        user_input = transcribe_with_groq(audio_filepath, api_key=API_BASE)

    response = user_question(user_query=user_input, api_key=API_BASE)
    text_to_speech_with_gtts(input_text=response, output_filepath="ai_audio_answer.mp3")

    st.session_state.chat_history.append((user_input, response))
    st.rerun()


