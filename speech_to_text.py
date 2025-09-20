

from groq import Groq
import speech_recognition as sr
from pydub import AudioSegment
from io import BytesIO
import logging

# Create recognizer globally
recognizer = sr.Recognizer()

#  Do one-time calibration when the app starts
try:
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=2)
except Exception as e:
    logging.error(f"Microphone calibration failed: {e}")

# Function to record audio and save it as an MP3 file
def record_audio(file_path, timeout=20, phrase_time_limit=None):
    """
    Function to record audio from the microphone and save it as an MP3 file.
    Args:
    file_path (str): Path to save the recorded audio file.
    timeout (int): Maximum time to wait for a phrase to start (in seconds).
    phrase_time_limit (int): Maximum time for the phrase to be recorded (in seconds).
    """
    try:
        with sr.Microphone() as source:
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            wav_data = audio.get_wav_data()
            sound = AudioSegment.from_wav(BytesIO(wav_data))
            sound.export(file_path, format="mp3", bitrate="128k")
    except Exception as e:
        logging.error(f"An error occurred: {e}")



# Function to transcribe audio using Groq API
def transcribe_with_groq(audio_filepath, api_key):
    """Transcribe audio using Groq API with provided API key"""
  
    client=Groq(api_key=api_key)
    stt_model="whisper-large-v3"
    audio_file=open(audio_filepath, "rb")
    transcription=client.audio.transcriptions.create(
        model=stt_model,
        file=audio_file,
        language="ur"
    )
    audio_file.close()
    return transcription.text
