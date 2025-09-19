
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
from gtts import gTTS
import os

def text_to_speech_with_gtts(input_text, output_filepath="ai_response.mp3"):
    """
    Convert text to speech using gTTS.
    Saves the MP3 and returns the path (no server-side playback).
    """
    if not input_text:
        input_text = "No response."
    tts = gTTS(text=input_text, lang="ur", slow=False)
    tts.save(output_filepath)
    return output_filepath


