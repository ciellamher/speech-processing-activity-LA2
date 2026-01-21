import speech_recognition as sr
import pyttsx3
import os
import platform
from gtts import gTTS

# Initialize TTS with the macOS 'nsss' driver specifically
if platform.system() == "Darwin":
    engine = pyttsx3.init(driverName='nsss')
else:
    engine = pyttsx3.init()

def run_mla2():
    r = sr.Recognizer()
    
    # 1. Microphone Detection (Task 2)
    mic_list = sr.Microphone.list_microphone_names()
    if not mic_list:
        print("No microphone found!")
        return
    print(f"Microphone found: {mic_list[0]}")

    # 2. Speech to Text (Task 3)
    with sr.Microphone() as source:
        print("\n[STT] I am listening... please say something clearly.")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)
        
        # Save recording.wav directly in the current folder
        with open("recording.wav", "wb") as f:
            f.write(audio.get_wav_data())
        print("Voice saved as 'recording.wav'")

    try:
        print("Transcribing voice to text...")
        text_output = r.recognize_google(audio) 
        print(f"SUCCESS! You said: {text_output}")
        
        # Speak the transcription out loud
        engine.say(f"I heard you say {text_output}")
        engine.runAndWait()

    except Exception as e:
        print(f"STT Error: {e}")

    # 3. Interactive Text to Speech
    print("\n--- Interactive TTS ---")
    custom_text = input("What would you like me to say? ")
    
    # Save and speak
    print(f"Speaking out loud and saving...")
    
    # Use gTTS to save as MP3
    output_file = "output_audio.mp3"
    tts = gTTS(text=custom_text, lang='en')
    tts.save(output_file)
    
    # Speak using pyttsx3 for immediate playback
    engine.say(custom_text)
    engine.runAndWait()
    
    # Check if the file exists and notify user
    if os.path.exists(output_file):
        print(f"SUCCESS: '{output_file}' has been saved.")
    else:
        print("ERROR: File was not created.")

if __name__ == "__main__":
    run_mla2()
    
    # Task 4: Identification
    print("\n" + "="*30)
    print("Graciella Jimenez")
    print("CS-301")
    print("="*30)