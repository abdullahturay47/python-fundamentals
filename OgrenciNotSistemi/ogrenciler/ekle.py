def ogrenci_ekle(ogrenciler):
    print("Öğrenci ekleme bölümüne hoş geldiniz.")

    ad = input("Adınız: ")
    soyad = input("Soyadınız: ")

    notlar = []

    ogrenci = {
        "ad": ad + " " + soyad,
        "notlar": notlar
    }

    ogrenciler.append(ogrenci)

    print("Öğrenci başarıyla eklendi.")