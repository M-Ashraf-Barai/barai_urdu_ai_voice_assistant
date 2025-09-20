# Barai – Urdu Voice AI Assistant

Barai is a voice-enabled AI chatbot that allows users to interact in Urdu using speech. It leverages Groq's Whisper and Llama models for speech-to-text and conversational AI, and uses gTTS for text-to-speech responses. The app is built with Streamlit for a simple web interface.

## Features
- Record your voice in Urdu and get instant AI responses
- Uses Groq Whisper for speech recognition
- Uses Llama-3.3-70b for chat responses
- Text-to-speech with gTTS for Urdu
- Simple, modern Streamlit UI

## Files
- `main.py`: Streamlit app, UI, and main logic
- `speech_to_text.py`: Audio recording and transcription
- `text_to_speech.py`: Converts text to speech and plays audio
- `user_questions.py`: Handles AI chat logic with Groq Llama
- `ai_audio_answer.mp3`, `user_audio_question.mp3`: Audio files for responses and user input
- `pyproject.toml`, `uv.lock`: Dependency management

## Setup
1. Install uv if not already:
   ```
   pip install uv
   ```
2. Install dependencies:
   ```
   uv sync
   ```
   Or manually install:
   ```
   uv add "streamlit>=1.49.1" "groq>=0.31.0" "langchain-groq>=0.3.8" "gtts>=2.5.4" "pydub>=0.25.1" "speechrecognition>=3.14.3" "pyaudio==0.2.14" "pygame>=2.6.1"
   ```
3. Run the app:
   ```
   uv run streamlit run main.py
   ```

## Usage
- Enter your Groq API key in the sidebar.
- Click "Speak Now" and ask your question in Urdu.
- The AI will respond in both text and spoken Urdu.


## Notes
- Requires a working microphone and speakers.
- For best results, use a modern browser.

---

**Barai** – Your smart Urdu voice assistant!