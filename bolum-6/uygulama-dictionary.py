# aşağdaki öğrenci bilgilerini dictionary listesinde saklayınız 
 #  101 Yiğit Bilgi 2010 (40,80,90)
 #  102 Ada Bilgi 2012 (80,80,80)
 #  103 Çınar Turan 2017 (70,70,70)

#klavyeden girilen öğrenci numarasına dictionary listesinde saklayınız

ogrenciler = {
    101: {
        "ad": "Yiğit",
        "soyad": "bilgi",
        "dogumyili": 2010,
        "notlar": (40,80,90)
    },
    102: {
        "ad": "Ada",
                "soyad": "bilgi",
                "dogumyili": 2012,
                "notlar": (80,80,80)

    },
    103:{

        "ad": "cınar",
                "soyad": "turan",
                "dogumyili": 2017,
                "notlar": (70,70,70)

    }


}  

ogrencino = int(input("ogrenci no:"))
ogrenci = ogrenciler[ogrencino]
ortalama = (ogrenci ["notlar"][0] + ogrenci ["notlar"][1] +ogrenci ["notlar"][2]) /3

print(f"{ogrencino} numaralı {ogrenci["ad"]} {ogrenci["soyad"]} ismindeki öğrencinin yaşı {2026 - ogrenci ["dogumyili"]} ve not ortalaması {ortalama }")
