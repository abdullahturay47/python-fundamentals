# 1- girilen sayılardan hangisi büyük

# sayi1 = input('1.sayı: ')
# sayi2 = input('2.sayı: ')

# if sayi1>sayi2:
#     print('1.sayı daha büyük')
# elif sayi1==sayi2:
#     print('sayılar eşit')
# else : 
#     print('2. sayı daha büyük')    
 
# 2- girilen sayının tek çift olduğunu kontrol edelim

# sayı = int(input('bir sayı giriniz: '))

# if sayı % 2 == 0 :
#     print("girilen sayı çifttir")
# else :
#     print("tektir")    

# 3- bir öğrencinin girilen 3 notuna başarı durumunu kontrol et 50 ve üstüyse başarılı

not1 = int(input('1.not:'))
not2 = int(input('2.not:'))
not3 = int(input('3.not:'))

ortalama= (not1+not2+not3) / 3

if ortalama>=50 :
    print("başarılı")
else:
    print("başarısız")    

