programlama_dilleri = ["Python","C#","Java","Javascript"]

sonuc = programlama_dilleri
sonuc = type(programlama_dilleri)
sonuc = programlama_dilleri[0:2]
sonuc = programlama_dilleri[:2]
sonuc = programlama_dilleri[:]
sonuc = programlama_dilleri[-3:-1]
sonuc = programlama_dilleri[-3:]

#Güncelleme

programlama_dilleri[2] = "Php"

sonuc = programlama_dilleri
sonuc = len(programlama_dilleri)
sonuc = programlama_dilleri + ["Go","Delphi"]

sonuc = "Python" in programlama_dilleri # içinde varmı true false döner
sonuc = "APO" in programlama_dilleri

del programlama_dilleri[0]

for dil in programlama_dilleri:
    print(dil)


# print(sonuc)