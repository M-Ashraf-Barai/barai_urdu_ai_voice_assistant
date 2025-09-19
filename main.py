
# import streamlit as st
# from speech_to_text import record_audio, transcribe_with_groq
# from user_questions import user_question
# from text_to_speech import text_to_speech_with_gtts

# st.sidebar.title("Configuration")
# # Groq api key input
# API_BASE = st.sidebar.text_input("Enter your **Groq Api Key** here", type="password")
# # File path to save user audio
# audio_filepath = "user_audio_question.mp3"

# def process_audio_and_chat(chat_history):
#     """Capture audio, transcribe, query AI, and return updated chat history"""
#     # function to record audio and save as mp3
#     record_audio(file_path=audio_filepath)
#     # transcribe audio to text
#     user_input = transcribe_with_groq(audio_filepath, api_key=API_BASE)

#     if "khuda hafiz" in user_input.lower():
#         st.warning("👋 Goodbye detected. Ending conversation.")
#         return chat_history, True

#     response = user_question(user_query=user_input, api_key=API_BASE)
#     # Convert AI response to speech and play it
#     text_to_speech_with_gtts(input_text=response, output_filepath="ai_response.mp3")
    

#     chat_history.append((user_input, response))
#     return chat_history, False

# # Streamlit page configuration
# st.set_page_config(page_title="Barai – Your Voice AI Assistant", layout="wide")
# # Page title
# # ✅ Add sticky custom footer
# st.markdown(
#     """
#     <style>
#     #MainMenu {visibility: hidden;} /* Hide hamburger menu */
#     header {visibility: hidden;}    /* Hide Streamlit header */
#     footer {visibility: hidden;}    /* Hide default footer */

#     /* Custom sticky footer */
#     .custom-footer {
#         position: fixed;
#         bottom: 0;
#         left: 0;
#         width: 100%;
#         background-color: white;
#         text-align: center;
#         padding: 10px;
#         font-size: 14px;
#         color: gray;
#         border-top: 1px solid #ddd;
#         z-index: 9999;
#     }
#     </style>

#     <div class="custom-footer">
#         © 2025 Barai – Built with ❤️ by <b>M-Ashraf-Barai</b>
#     </div>
#     """,
#     unsafe_allow_html=True
# )


# st.markdown(
#     "<h1 style='color: orange; text-align: center; font-size: 3em;'>👩  Barai – Urdu Voice AI Assistant</h1>",
#     unsafe_allow_html=True
# )
# # Initialize chat history in session state
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# # Chat display
# chat_container = st.container()
# # Display chat messages
# for user_msg, bot_msg in st.session_state.chat_history:
    
#      st.markdown(
#             f"""
#             <div style='text-align: center; margin: 15px 0;'>
#                 <div style='background: #d0ebff; display: inline-block; 
#                             padding: 12px 18px; border-radius: 12px; 
#                             margin-bottom: 8px; max-width: 70%;'>
#                     <b>🤵 You:</b> {user_msg}
#                 </div><br>
#                 <div style='background: #ffe0b3; display: inline-block; 
#                             padding: 12px 18px; border-radius: 12px; 
#                             max-width: 70%;'>
#                     <b>👩 Barai:</b> {bot_msg}
#                 </div>
#             </div>
#             """,
#             unsafe_allow_html=True,
#         )
     
# # Clear chat
# if st.button("🧹 Clear Chat"):
#     st.session_state.chat_history = []
#     st.rerun()


# st.markdown(
#     """
#     <style>
#     div[data-testid="stButton"][data-testid="floating_speak"] {
#         position: fixed;
#         bottom: 20px;
#         right: 20px;
#         z-index: 9999;
#     }
#     div[data-testid="stButton"][data-testid="floating_speak"] button {
#         background: orange;
#         color: white;
#         font-weight: bold;
#         padding: 14px 22px;
#         border-radius: 12px;
#         border: none;
#         cursor: pointer;
#         box-shadow: 0 4px 8px rgba(0,0,0,0.3);
#         font-size: 16px;
#     }
#     div[data-testid="stButton"][data-testid="floating_speak"] button:hover {
#         background: darkorange;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True,
# )

# # Floating Speak Now button
# if API_BASE and st.button("🎤 Speak Now", key="floating_speak"):
#     st.session_state.chat_history, stop = process_audio_and_chat(
#         st.session_state.chat_history, 
       
#     )
    
#     if stop:
#         st.stop()
#     st.rerun()



# **************************************
# import os
# import streamlit as st
# from speech_to_text import record_audio, transcribe_with_groq
# from user_questions import user_question
# from text_to_speech import text_to_speech_with_gtts

# # Page & layout
# st.set_page_config(page_title="Barai – Your Voice AI Assistant", layout="wide")
# st.sidebar.title("Configuration")

# # Groq API key input (store in session or env)
# API_BASE = st.sidebar.text_input("Enter your **Groq Api Key** here", type="password")
# if API_BASE:
#     # also set environment so transcribe/user_question can use it if needed
#     os.environ["GROQ_API_KEY"] = API_BASE

# audio_filepath_local = "user_audio_question_local.mp3"  # used by local record_audio
# uploaded_audio_path = "user_audio_upload.wav"
# ai_audio_path = "ai_response.mp3"

# st.markdown(
#     "<h1 style='color: orange; text-align: center; font-size: 2.6em;'>👩 Barai – Urdu Voice AI Assistant</h1>",
#     unsafe_allow_html=True,
# )

# # Footer (sticky)
# st.markdown(
#     """
#     <style>
#     #MainMenu {visibility: hidden;}
#     header {visibility: hidden;}
#     footer {visibility: hidden;}
#     .custom-footer {
#         position: fixed;
#         bottom: 0;
#         left: 0;
#         width: 100%;
#         background-color: white;
#         text-align: center;
#         padding: 8px;
#         font-size: 13px;
#         color: gray;
#         border-top: 1px solid #eee;
#         z-index: 9999;
#     }
#     </style>
#     <div class="custom-footer">© 2025 Barai – Built with ❤️ by <b>M-Ashraf-Barai</b></div>
#     """,
#     unsafe_allow_html=True,
# )

# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# st.write("### Conversation")
# # display chat
# for u, a in st.session_state.chat_history:
#     st.markdown(
#         f"""
#         <div style="text-align:center; margin:10px 0;">
#             <div style="display:inline-block; max-width:75%; background:#d0ebff; padding:10px 14px; border-radius:12px;">
#                 <b>🤵 You:</b> {u}
#             </div>
#             <div style="height:6px;"></div><br>
#             <div style="display:inline-block; max-width:75%; background:#ffe0b3; padding:10px 14px; border-radius:12px;">
#                 <b>👩 Barai:</b> {a}
#             </div>
#         </div>
#         """,
#         unsafe_allow_html=True,
#     )

# # Controls area (centered)
# st.markdown("<br/>")
# col1, col2 = st.columns([1, 1])
# with col1:
#     if st.button("🧹 Clear Chat"):
#         st.session_state.chat_history = []
#         st.experimental_rerun()
# with col2:
#     # option: use local microphone (dev only)
#     use_local_mic = st.checkbox("Use local mic (dev only)", value=False)

# st.markdown("---")
# st.write("### Input (preferred: upload an audio file recorded from your device)")
# uploaded_file = st.file_uploader("Upload your voice (WAV or MP3)", type=["wav", "mp3"])

# # Process flow: either uploaded_file OR local recording (if checked)
# def run_workflow(audio_path):
#     if not API_BASE:
#         st.error("Please enter your Groq API key in the sidebar before using the assistant.")
#         return

#     # 1) transcribe
#     with st.spinner("Transcribing audio..."):
#         user_text = transcribe_with_groq(audio_path, api_key=API_BASE)
#     if user_text is None:
#         st.error("Transcription failed.")
#         return

#     # 2) get response from AI
#     with st.spinner("Querying AI..."):
#         ai_response = user_question(user_text, api_key=API_BASE)

#     # 3) text->speech
#     with st.spinner("Generating speech..."):
#         out_file = text_to_speech_with_gtts(ai_response, output_filepath=ai_audio_path)

#     # 4) update chat and play audio
#     st.session_state.chat_history.append((user_text, ai_response))
#     st.success("Done — playing response.")
#     st.audio(out_file, format="audio/mp3")

# # If user uploaded audio, save and process
# if uploaded_file is not None:
#     # save uploaded to disk
#     with open(uploaded_audio_path, "wb") as f:
#         f.write(uploaded_file.getbuffer())
#     run_workflow(uploaded_audio_path)

# # If user asked to use local mic (dev), show a button to record
# if use_local_mic:
#     st.info("Using local mic: only works when you run this app locally (not on Streamlit Cloud).")
#     if st.button("🔴 Record from local microphone (dev only)"):
#         # record_audio will attempt to use microphone (pyaudio/speech_recognition).
#         # It will fail on Streamlit Cloud. That's why it's behind checkbox/button.
#         try:
#             record_audio(file_path=audio_filepath_local)
#             run_workflow(audio_filepath_local)
#         except Exception as e:
#             st.error(f"Local recording failed: {e}")

# # Floating Speak Now (alternative trigger) - kept for compatibility
# st.markdown(
#     """
#     <style>
#     .floating-btn-wrap {
#         position: fixed;
#         right: 18px;
#         bottom: 80px;
#         z-index: 9998;
#     }
#     .floating-btn {
#         background: orange;
#         color: white;
#         padding: 12px 16px;
#         border-radius: 10px;
#         font-weight: bold;
#         border: none;
#         cursor: pointer;
#         box-shadow: 0 4px 8px rgba(0,0,0,0.15);
#     }
#     .floating-btn:hover { background: darkorange; }
#     </style>
#     <div class="floating-btn-wrap">
#         <button onclick="document.querySelector('input[type=file]').click()" class="floating-btn">🎤 Upload / Speak</button>
#     </div>
#     """,
#     unsafe_allow_html=True,
# )




#*******************************************

import streamlit as st
from speech_to_text import record_audio, transcribe_with_groq
from user_questions import user_question
from text_to_speech import text_to_speech_with_gtts

st.sidebar.title("Configuration")
API_BASE = st.sidebar.text_input("Enter your **Groq Api Key** here", type="password")
audio_filepath = "user_audio_question.mp3"

def process_audio_and_chat(chat_history, audio_source="file"):
    """
    Capture audio (mic or uploaded), transcribe, query AI, return updated chat history.
    audio_source: "mic" or "file"
    """
    if audio_source == "mic":
        try:
            record_audio(file_path=audio_filepath)
        except Exception as e:
            st.warning("Microphone input not available in deployed environment. Please upload audio instead.")
            return chat_history, False
    # Transcribe audio
    user_input = transcribe_with_groq(audio_filepath, api_key=API_BASE)

    if "khuda hafiz" in user_input.lower():
        st.warning("👋 Goodbye detected. Ending conversation.")
        return chat_history, True

    response = user_question(user_query=user_input, api_key=API_BASE)
    text_to_speech_with_gtts(input_text=response, output_filepath="ai_response.mp3")

    chat_history.append((user_input, response))
    return chat_history, False

# --- Streamlit UI ---
st.set_page_config(page_title="Barai – Your Voice AI Assistant", layout="wide")
st.markdown(
    "<h1 style='color: orange; text-align: center; font-size: 3em;'>👩  Barai – Urdu Voice AI Assistant</h1>",
    unsafe_allow_html=True
)

# Chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Audio input options
st.sidebar.markdown("### Audio Input Method")
audio_method = st.sidebar.radio("Choose input method:", ("Upload Audio", "Use Microphone"))

if audio_method == "Upload Audio":
    uploaded_file = st.file_uploader("Upload your audio question", type=["mp3", "wav"])
    if uploaded_file:
        with open(audio_filepath, "wb") as f:
            f.write(uploaded_file.read())
        st.session_state.chat_history, stop = process_audio_and_chat(st.session_state.chat_history, audio_source="file")
        if stop:
            st.stop()
        st.rerun()
else:
    if st.button("🎤 Record & Ask", key="mic_button"):
        st.session_state.chat_history, stop = process_audio_and_chat(st.session_state.chat_history, audio_source="mic")
        if stop:
            st.stop()
        st.rerun()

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
