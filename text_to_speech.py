import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
import elevenlabs
from pydub import AudioSegment
from pydub.playback import play

load_dotenv()
ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY")

def text_to_speech_with_elevenlabs(input_text, output_filepath):
    client = ElevenLabs(api_key=ELEVENLABS_API_KEY)
    audio = client.text_to_speech.convert(
        text=input_text,
        voice_id="ZF6FPAbjXT4488VcRRnw",
        model_id="eleven_multilingual_v2",
        output_format="mp3_22050_32",
    )

    # ✅ Save audio to file
    elevenlabs.save(audio, output_filepath)

    # ✅ Read from the file (NOT from the generator again)
    try:
        mp3_audio = AudioSegment.from_file(output_filepath, format="mp3")
        play(mp3_audio)
    except Exception as e:
        print(f"⚠️ Error playing audio: {e}")
