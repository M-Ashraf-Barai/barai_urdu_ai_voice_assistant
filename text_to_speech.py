




from gtts import gTTS
import io
import pygame  # pygame can play wav/mp3 

def text_to_speech_with_gtts(input_text, output_filepath):
    
    tts = gTTS(text=input_text, lang="ur", slow=False)
    mp3_fp = io.BytesIO()
    tts.write_to_fp(mp3_fp)
    mp3_fp.seek(0)

    # Save to file (optional)
    with open(output_filepath, "wb") as f:
        f.write(mp3_fp.read())

    # Play using pygame 
    pygame.mixer.init()
    pygame.mixer.music.load(output_filepath)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():  # Wait until playback finishes
        continue

    pygame.mixer.music.stop()
    pygame.mixer.quit()



