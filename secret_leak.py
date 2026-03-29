import os
AWS_SECRET_KEY = os.getenv("AWS_SECRET_KEY", "GUVENLI_VARSAYILAN_ANAHTAR")

def connect():
    print("Bağlantı güvenli yöntemlerle başlatılıyor...")
