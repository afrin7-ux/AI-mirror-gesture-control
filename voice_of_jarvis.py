import speech_recognition as sr

r = sr.Recognizer()
with sr.Microphone() as source:
    print("🎤 Speak something...")
    audio = r.listen(source)
    print("✅ Captured, now recognizing...")
    try:
        text = r.recognize_google(audio)
        print("You said:", text)
    except Exception as e:
        print("Error:", e)


