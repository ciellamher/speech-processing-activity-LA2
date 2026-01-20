import speech_recognition as sr
import os

folder_name = "MLA_Activity"
if not os.path.exists(folder_name):
    os.makedirs(folder_name)
    print(f"Folder '{folder_name}' created.")

def check_microphone():
    print("--- System Check ---")
    mic_list = sr.Microphone.list_microphone_names()
    
    if mic_list:
        print(f"SUCCESS: Microphone detected!")
        print(f"Device Name: {mic_list[0]}")
        return True
    else:
        print("ERROR: No microphone found. Check System Settings > Privacy > Microphone.")
        return False

def record_audio():
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("\nAdjusting for background noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("RECORDING: Please say a short statement...")
            audio = recognizer.listen(source, timeout=5)
            
            # Saving to the folder
            file_path = os.path.join(folder_name, "recording.wav")
            with open(file_path, "wb") as f:
                f.write(audio.get_wav_data())
            print(f"File saved successfully at: {file_path}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    if check_microphone():
        record_audio()

print("\n" + "="*30)
print("Graciella Mhervie D. Jimenez")
print("CS-301")
print("="*30)