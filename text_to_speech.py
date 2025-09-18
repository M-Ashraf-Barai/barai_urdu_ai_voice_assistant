from gtts import gTTS
from pydub import AudioSegment
from pydub.playback import play

# text to speech function
def text_to_speech_with_gtts(input_text,output_filepath):
   
    # generate speech
    audioobj = gTTS(text=input_text, lang="ur", slow=False)
    audioobj.save(output_filepath)
    sound = AudioSegment.from_mp3(output_filepath)
    play(sound)


