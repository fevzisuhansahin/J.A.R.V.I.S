# import libs(speech_recognition, gtts, playsound, os, dotenv)
import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import os
from dotenv import load_dotenv

# load data from .env file
load_dotenv()

def speak(text):
    # convert the recognized text back to speech using gTTS
        tts = gTTS(text=text, lang='tr')
        response_file = "response.mp3"
        tts.save(response_file)

        # play response audio file using playsound
        playsound(response_file)
        os.remove(response_file) # delete the file immediately after playing

def listenAndRespond():
    # create recognizer object
    r = sr.Recognizer()
    r.pause_threshold = 2 # set a pause threshold for recognizer
    
    # create microphone object
    mic = sr.Microphone()
    with mic as source:
        # analyze noise level and adjust
        print("Analyzing noise level...")
        r.adjust_for_ambient_noise(source)
        
    # speak("Hello! I am JARVIS. How can I help you. Say 'kapat' or 'çıkış' to exit.")
    speak("Merhaba! Ben J.A.R.V.I.S. Size nasıl yardımcı olabilirim?")
    
        
    while True:
        try:
            # listen from the mic and record the audio
            with mic as source:
                print(f"energy threshold: {r.energy_threshold}")
                print(f"Dynamic energy threshold: {r.dynamic_energy_threshold}")
                print("Listening...")
                # listen and record audio
                audio = r.listen(source)

            # convert the recorded audio to text with Google Web Speech API
            print("Trying to recognize the speech...")
            # use language parameter for Turkish
            speech = r.recognize_google(audio, language='tr-TR') # type: ignore
            # if the speech is recognized, print the text
            print(f"You: {speech}")
            
            # exit the loop if the user says "exit" or "quit"
            if "kapat" in speech.lower() or "çıkış" in speech.lower():
                print("Closing the program...")
                speak("See you later!")
                break # break the loop

            speak(speech)

        # if the speech is not recognized, print an error message
        except sr.UnknownValueError:
            print("Sorry, I could not understand")
        except sr.RequestError as e:
            print(f"Google don't recieve response from speech-recognition service; {e}")

# main program in an infinite loop
if __name__ == "__main__":
    listenAndRespond()