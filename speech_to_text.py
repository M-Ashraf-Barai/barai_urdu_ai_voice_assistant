
# import os
# from groq import Groq
# import logging
# import speech_recognition as sr
# from pydub import AudioSegment
# from io import BytesIO



# # logging configuration
# logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
# # record audio function
# def record_audio(file_path, timeout=20, phrase_time_limit=None):
#     """
#     Function to record audio from the microphone and save it as an MP3 file.
#     Args:
#     file_path (str): Path to save the recorded audio file.
#     timeout (int): Maximum time to wait for a phrase to start (in seconds).
#     phrase_time_lfimit (int): Maximum time for the phrase to be recorded (in seconds).
#     """
#     recognizer = sr.Recognizer()
    
#     try:
#         with sr.Microphone() as source:
#             logging.info("Adjusting for ambient noise...")
#             recognizer.adjust_for_ambient_noise(source, duration=1)
#             logging.info("Start speaking now...")
#             audio_data = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
#             logging.info("Recording complete.")
#             wav_data = audio_data.get_wav_data()
#             audio_segment = AudioSegment.from_wav(BytesIO(wav_data))
#             audio_segment.export(file_path, format="mp3", bitrate="128k")
#             logging.info(f"Audio saved to {file_path}")

#     except Exception as e:
#         logging.error(f"An error occurred: {e}")


# # transcribe audio function
# def transcribe_with_groq(audio_filepath, api_key):
#     """Transcribe audio using Groq API with provided API key"""
#     # Initialize Groq client
#     client=Groq(api_key=api_key)
#     stt_model="whisper-large-v3"
#     audio_file=open(audio_filepath, "rb")
#     transcription=client.audio.transcriptions.create(
#         model=stt_model,
#         file=audio_file,
#         language="ur"
#     )
   
#     return transcription.text

# ***********************
# speech_to_text.py
# import os
# import logging
# from groq import Groq

# # Optional local dependencies (only used in local dev)
# try:
#     import speech_recognition as sr
#     from pydub import AudioSegment
#     from io import BytesIO
#     HAS_SR = True
# except Exception:
#     HAS_SR = False

# logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# def record_audio(file_path, timeout=20, phrase_time_limit=None):
#     """
#     Local-only: record from microphone using SpeechRecognition + pydub.
#     Only call this locally (not on Streamlit Cloud).
#     """
#     if not HAS_SR:
#         raise RuntimeError("Local recording requires speech_recognition + pydub installed.")
#     recognizer = sr.Recognizer()
#     try:
#         with sr.Microphone() as source:
#             logging.info("Adjusting for ambient noise...")
#             recognizer.adjust_for_ambient_noise(source, duration=1)
#             logging.info("Start speaking now...")
#             audio_data = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
#             logging.info("Recording complete.")
#             wav_data = audio_data.get_wav_data()
#             audio_segment = AudioSegment.from_wav(BytesIO(wav_data))
#             audio_segment.export(file_path, format="mp3", bitrate="128k")
#             logging.info(f"Audio saved to {file_path}")
#     except Exception as e:
#         logging.error(f"An error occurred during local recording: {e}")
#         raise

# def transcribe_with_groq(audio_filepath, api_key):
#     """
#     Transcribe an audio file using Groq API.
#     Returns transcribed text string on success, or None on failure.
#     """
#     if not api_key:
#         raise ValueError("API key is required for transcription (transcribe_with_groq).")

#     client = Groq(api_key=api_key)
#     stt_model = "whisper-large-v3"
#     with open(audio_filepath, "rb") as audio_file:
#         transcription = client.audio.transcriptions.create(
#             model=stt_model,
#             file=audio_file,
#             language="ur"
#         )
#     # transcription.text is returned by the Groq client
#     return transcription.text





# ******************************************

import logging
import speech_recognition as sr
from pydub import AudioSegment
from io import BytesIO
from groq import Groq

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def record_audio(file_path, timeout=20, phrase_time_limit=None):
    """
    Record audio from the microphone (local only) and save as MP3.
    """
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        logging.info("Adjusting for ambient noise...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        logging.info("Start speaking now...")
        audio_data = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
        wav_data = audio_data.get_wav_data()
        audio_segment = AudioSegment.from_wav(BytesIO(wav_data))
        audio_segment.export(file_path, format="mp3", bitrate="128k")
        logging.info(f"Audio saved to {file_path}")

def transcribe_with_groq(audio_filepath, api_key):
    """
    Transcribe audio file using Groq API.
    """
    client = Groq(api_key=api_key)
    stt_model = "whisper-large-v3"
    with open(audio_filepath, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model=stt_model,
            file=audio_file,
            language="ur"
        )
    return transcription.text
