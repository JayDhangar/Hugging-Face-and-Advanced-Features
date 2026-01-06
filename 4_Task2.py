from gtts import gTTS

text = "Hello, How may I help you."
tts = gTTS(text=text, lang="en")
tts.save("speech.mp3")

print("Voice generated successfully: speech.mp3")

