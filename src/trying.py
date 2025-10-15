# import libs
import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import os
from dotenv import load_dotenv

# load data from .env file
load_dotenv()

# --- 1. OTOMATİK MİKROFON BULMA FONKSİYONU EKLENDİ ---
def find_working_microphone():
    """Sistemdeki tüm mikrofonları tarar, çalışanı bulur ve index'ini döndürür."""
    print("Aktif bir mikrofon aranıyor, lütfen bekleyin...")
    for index, name in enumerate(sr.Microphone.list_microphone_names()):
        # Mikrofonları test etme mantığı (basitleştirilmiş)
        try:
            r_test = sr.Recognizer()
            with sr.Microphone(device_index=index) as source:
                r_test.adjust_for_ambient_noise(source)
            print(f"Başarılı! Kullanılacak mikrofon: Index {index} - {name}")
            return index
        except Exception:
            continue
    return None

# --- 3. SESLENDİRME İÇİN AYRI BİR FONKSİYON OLUŞTURULDU ---
def speak(text):
    """Verilen metni seslendirir ve geçici ses dosyasını siler."""
    print(f"J.A.R.V.I.S: {text}")
    tts = gTTS(text=text, lang='tr')
    response_file = "response.mp3"
    tts.save(response_file)
    playsound(response_file)
    os.remove(response_file)

# main program
if __name__ == "__main__":
    # Program başlarken mikrofonu otomatik bul
    MIC_INDEX = find_working_microphone()

    if MIC_INDEX is None:
        print("Çalışan bir mikrofon bulunamadı. Program sonlandırılıyor.")
    else:
        r = sr.Recognizer()
        r.pause_threshold = 1.5
        
        # --- 2. GÜRÜLTÜ AYARI DÖNGÜNÜN DIŞINA ALINDI ---
        # Mikrofon kaynağını döngü dışında bir kez tanımla
        mic = sr.Microphone(device_index=MIC_INDEX)
        with mic as source:
            print("Ortam gürültüsü analiz ediliyor...")
            r.adjust_for_ambient_noise(source)
        
        speak("Merhaba! Ben J.A.R.V.I.S. Size nasıl yardımcı olabilirim?")
        
        # Ana döngü
        while True:
            try:
                with mic as source:
                    print("\nDinliyorum...")
                    audio = r.listen(source)

                print("Anlaşılmaya çalışılıyor...")
                speech = r.recognize_google(audio, language='tr-TR') # type: ignore
                print(f"Siz: {speech}")
                
                # Komut işleme
                if "kapat" in speech.lower() or "çıkış" in speech.lower():
                    speak("Görüşmek üzere!")
                    break # Döngüyü sonlandır
                
                # Diğer tüm komutlar için şimdilik sadece eko yap
                speak(speech)

            except sr.UnknownValueError:
                print("Üzgünüm, anlayamadım.")
            except sr.RequestError as e:
                print(f"Servis hatası; {e}")
                
                
# # import libs(speech_recognition, gtts, playsound, os, dotenv)
# import speech_recognition as sr
# from gtts import gTTS
# from playsound import playsound
# import os
# from dotenv import load_dotenv

# # load data from .env file
# load_dotenv()

# # create recognizer object
# r = sr.Recognizer()
# r.pause_threshold = 1.5 # set a pause threshold for recognizer

# def listenAndRespond():
#     try:
#         # create microphone object
#         mic = sr.Microphone()
#         # listen from the mic and record the audio
#         with mic as source:
#             print("Listening...")
#             # listen and record audio
#             audio = r.listen(source)

#         # convert the recorded audio to text with Google Web Speech API
#         print("Trying to recognize the speech...")
#         # use language parameter for Turkish
#         speech = r.recognize_google(audio, language='tr-TR') # type: ignore
        
#         # if the speech is recognized, print the text
#         print(f"You said: {speech}")
        
#         # exit the loop if the user says "exit" or "quit"
#         if "kapat" in speech.lower() or "çıkış" in speech.lower():
#             print("Closing the program...")
#             return False # return False to break the loop

#         # convert the recognized text back to speech using gTTS
#         tts = gTTS(text=speech, lang='tr')
#         response_file = "response.mp3"
#         tts.save(response_file)

#         # play response audio file using playsound
#         playsound(response_file)
#         os.remove(response_file) # delete the file immediately after playing

#     # if the speech is not recognized, print an error message
#     except sr.UnknownValueError:
#         print("Sorry, I could not understand")
#     except sr.RequestError as e:
#         print(f"Google don't recieve response from speech-recognition service; {e}")

#     return True # return True to continue the loop

# # main program in an infinite loop
# if __name__ == "__main__":
#     print("Hello! I am J.A.R.V.I.S. Say 'kapat' or 'çıkış' to exit.")
#     # analyze noise level and adjust
#     r.adjust_for_ambient_noise(sr.Microphone())
#     while listenAndRespond():
#         pass # continue the loop until the function returns False