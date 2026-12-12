# Bir öğrencinin 2 yazılı 1 sözlü notunu alarak hesaplayınuz ve hesaplanan ortalamaya göre not aralığına karşılık gelen değerlendirmeyi yazınız 

# 0 -24  => 0 
# 25-44  => 1 
# 45-54  => 2 
# 55-69  => 3 
# 70-84  => 4
# 85-100 => 5

yazili1 = float(input("1. yazılı notu: "))
yazili2 = float(input("2. yazılı notu: "))
sozlu = float(input("sözlü notu: "))

ortalama =(yazili1 + yazili2 + sozlu) / 3

# 1. YOL

# if 0 <= ortalama < 25:
#     print(f"Ortalamanız: {ortalama} ve değerlendirme notu: 0")
# elif 25 <= ortalama < 45:
#     print(f"Ortalamanız: {ortalama} ve değerlendirme notu: 1")    
# elif 45 <= ortalama < 55:
#      print(f"Ortalamanız: {ortalama} ve değerlendirme notu: 2")      
# elif 55 <= ortalama < 70:
#     print(f"Ortalamanız: {ortalama} ve değerlendirme notu: 3")      
# elif 70 <= ortalama < 85:
#      print(f"Ortalamanız: {ortalama} ve değerlendirme notu: 4")      
# elif 85 <= ortalama <= 100 :
#      print(f"Ortalamanız: {ortalama} ve değerlendirme notu: 5")
# else:
#     print("hesaplanmadı")          

# 2.YOL
if ortalama < 0 or ortalama > 100:
    notu = "Geçersiz"
elif ortalama < 25:
    notu = 0
elif ortalama < 45:
    notu = 1
elif ortalama < 55:
    notu = 2
elif ortalama < 70:
    notu = 3
elif ortalama < 85:
    notu = 4
else:
    notu = 5

print(f"Ortalamanız: {ortalama:.2f} ve değerlendirme notu: {notu}")