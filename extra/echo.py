# import libs(speech_recognition, gtts, playsound, os, dotenv)
import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import os
from dotenv import load_dotenv

# load data from .env file
load_dotenv()

# create recognizer object
r = sr.Recognizer()
r.pause_threshold = 2.0  # set a pause threshold for recognizer

try:
    # listen from the microphone and record the audio
    with sr.Microphone() as source:
        print("Please say something...")

        # analyze noise level and adjust
        r.adjust_for_ambient_noise(source)

        # listen and record audio
        audio = r.listen(source)

    # convert the recorded audio to text with Google Web Speech API
    print("Trying to recognize the speech...")
    try:
        # use language parameter for Turkish
        speech = r.recognize_google(audio, language='tr-TR')  # type: ignore

        # if the speech is recognized, print the text
        print(f"You said: {speech}")

        # convert the recognized text back to speech using gTTS
        tts = gTTS(text=speech, lang='tr')
        response_file = "response.mp3"
        tts.save(response_file)

        # play response audio file using playsound
        playsound(response_file)

    # if the speech is not recognized, print an error message
    except sr.UnknownValueError:
        print("Sorry, I could not understand")
    except sr.RequestError as e:
        print(
            f"Google don't recieve response from speech-recognition service; {e}")

finally:
    # finally delete the temporary audio file if it exists
    if 'response_file' in locals() and os.path.exists(response_file):
        os.remove(response_file)
        print("Temporary audio file deleted.")
