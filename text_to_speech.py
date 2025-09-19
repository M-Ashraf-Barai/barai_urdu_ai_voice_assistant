
# from gtts import gTTS
# from pydub import AudioSegment
# from pydub.playback import play

# # text to speech function
# def text_to_speech_with_gtts(input_text,output_filepath):
   
#     # generate speech
#     audioobj = gTTS(text=input_text, lang="ur", slow=False)
#     audioobj.save(output_filepath)
#     sound = AudioSegment.from_mp3(output_filepath)
#     play(sound)
    
# ******************
# text_to_speech.py
# from gtts import gTTS
# import os

# def text_to_speech_with_gtts(input_text, output_filepath="ai_response.mp3"):
#     """
#     Convert text to speech using gTTS.
#     Saves the MP3 and returns the path (no server-side playback).
#     """
#     if not input_text:
#         input_text = "No response."
#     tts = gTTS(text=input_text, lang="ur", slow=False)
#     tts.save(output_filepath)
#     return output_filepath


# *************************

from gtts import gTTS
import streamlit as st
from io import BytesIO

def text_to_speech_with_gtts(input_text, output_filepath=None):
    """
    Convert text to speech and play in browser using Streamlit.
    Args:
        input_text (str): Text to convert to speech.
        output_filepath (str): Optional local path to save MP3 (used for download if needed).
    """
    # Generate speech as mp3 in memory
    tts = gTTS(text=input_text, lang="ur", slow=False)
    audio_bytes = BytesIO()
    tts.write_to_fp(audio_bytes)
    audio_bytes.seek(0)

    # Play audio in Streamlit
    st.audio(audio_bytes, format="audio/mp3")

    # Optional: save locally if path provided
    if output_filepath:
        with open(output_filepath, "wb") as f:
            f.write(audio_bytes.getbuffer())


