import speech_recognition as sr

def transcribe_voice_input():
    r = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Listening...")
            audio = r.listen(source, timeout=5)
        return r.recognize_google(audio)
    except Exception as e:
        print("Voice input failed:", e)
        return ""