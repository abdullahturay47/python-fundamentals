kursAdi = "Btk Akademi Python İle Programlama Dersleri"
website = "https://www.btkakademi.gov.tr/"

# 1- ' kursAdi ' baş ve sondaki boşlukları sil

# sonuc = kursAdi.strip()

# 2- ' kursAdi ' tümünü küçük harf yap

# sonuc = kursAdi.lower()

# 3- 'website' kaç tane '.' var 

# sonuc = website.count(".")

# 4- 'website' https ile mi başlıyor

# sonuc = website.startswith("https")

# 5- 'website' tr ile mi bitiyor

# sonuc = website.endswith('tr/')

# 6- kursAdi içerisindeki tüm karakterler harfmi

# sonuc = kursAdi.isalpha() boşluk olursa false döner

# 7- kursAdi değişkenin içindeki tüm boşlukları "_" değiştir

# sonuc = kursAdi.replace (" ","_")

# 8- kursAdi değişkenibdeki python kelimesini reactJs ile değiştir

# sonuc = kursAdi.replace ("Python","ReactJs")

# 9- website değişkeni ww içeriyor mu 

# sonuc = website.find('ww')

# 10- kursAdi değişkenini listeye çeviriniz 

sonuc = kursAdi.split(' ')


print(sonuc[2])
print(sonuc)

