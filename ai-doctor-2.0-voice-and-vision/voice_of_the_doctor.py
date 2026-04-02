import os
from gtts import gTTS

# 1. This is your NEW free function (Lines 1-17)
def text_to_speech_with_gtts(input_text, output_filepath):
    """
    Free alternative to ElevenLabs.
    """
    language = "en"
    audioobj = gTTS(
        text=input_text,
        lang=language,
        slow=False
    )
    audioobj.save(output_filepath)
    print(f"✅ Success: Audio saved to {output_filepath}")

# 2. This is the test line that was fixed (Lines 20-21)
input_text = "Hi this is medibot ai assistant"
text_to_speech_with_gtts(input_text=input_text, output_filepath="gtts_testing.mp3")