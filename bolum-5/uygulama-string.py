# title = "Python ile programlama dersleri"

# #1- değişken içerisinde tekrar sayısı

# #2- python kelimesini alın

# #3- ilk 5 ve son 5 karakteri alın

# #4- teğişkeni tersten yazdırın

# #5- klavyeden verilen öğrenci bilgiseine örnek verilen cümleyi yazcırın

# #1 çözüm

# adet = len(title)
# print (adet)

# #2 çözüm

# print (title [:6])

# #3 çözüm

# print (title[:6])
# print(title[-5:])

# #4 çözüm 

# print(title[::-1])

#5 çözüm
ad = input('ad: ')
soyad = input('soyad: ')
not1 = float(input('1. not: '))
not2 = float(input('2. not: '))
notOrt = (not1 + not2) / 2

sonuc = f"Öğrenci: {ad} {soyad} 1. notu: {not1:g} 2. notu: {not2:g} Not ortalaması: {notOrt:.2f}"
print(sonuc)
