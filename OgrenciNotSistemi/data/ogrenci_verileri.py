import json

def ogrencileri_yukle():
    with open("data/ogrenciler.json", "r", encoding="utf-8") as dosya:
        ogrenciler = json.load(dosya)

    return ogrenciler