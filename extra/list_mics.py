import speech_recognition as sr

# list all mics connected to the system
for index, name in enumerate(sr.Microphone.list_microphone_names()):
    print(f"Microfon index: {index}, Name: \"{name}\"")