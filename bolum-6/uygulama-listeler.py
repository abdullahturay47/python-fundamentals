markalar = ["Toyota","Bmw","Renault","Mercedes"]

sonuc = len(markalar) #4
sonuc = markalar[0]   #toyota
sonuc = markalar[-1]  #mercedes
markalar [2] = "Togg"
sonuc = markalar
sonuc = "Togg" in markalar
sonuc = markalar [0:2]
sonuc = markalar + ["Ford","Citroen"]
del markalar [-1]
sonuc=markalar


ogrenci1= ["yiğit","bilgi",2010,[70,80,90]]
ogrenci2= ["ada","bilgi",2012,[70,70,80]]
ogrenci3= ["çınar","turan",2017,[60,60,90]]

ogrenciler = [ogrenci1,ogrenci2,ogrenci3]

yasyigit = 2026 - ogrenci1[2]
yasada = 2026 - ogrenci2[2]
yascınar = 2026 - ogrenci3[2]

ogrenciyas = [yasyigit,yasada,yascınar]

yigitnot = (ogrenci1[3][0] + ogrenci1[3][1] + ogrenci1[3][2] ) / 3
adanot = (ogrenci2[3][0] + ogrenci2[3][1] + ogrenci2[3][2] ) / 3
cınarnot = (ogrenci3[3][0] + ogrenci3[3][1] + ogrenci3[3][2] ) / 3

notort = [yigitnot,adanot,cınarnot]

print(notort)

