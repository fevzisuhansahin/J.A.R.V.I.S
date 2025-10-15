# mic_test.py
import speech_recognition as sr

# Test edilecek mikrofon index'ini buraya yazın
# Önce 21 (Kulaklık) ile deneyin
TEST_MIC_INDEX = 3 # Kendi mikrofon index'inizi buraya yazın

print(f"Test ediliyor: Mikrofon Index {TEST_MIC_INDEX}")

try:
    r = sr.Recognizer()
    with sr.Microphone(device_index=TEST_MIC_INDEX) as source:
        print("Mikrofon başarıyla açıldı. Bir saniye dinleniyor...")
        # Ortam gürültüsünü ayarlamayı deneyelim
        r.adjust_for_ambient_noise(source, duration=1)
        print("Test Başarılı! Bu mikrofon kullanılabilir.")

except Exception as e:
    print("\n--- HATA ---")
    print(f"Mikrofon index {TEST_MIC_INDEX} ile test başarısız oldu.")
    print(f"Hata Detayı: {e}")
    print("------------")