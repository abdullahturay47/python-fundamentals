mesaj = "btk akademi ,python kursu"

# sonuc = mesaj.upper() büyük harfe çevirir
# sonuc = mesaj.lower() küçük harfe çevirir
# sonuc = mesaj.title() baş harfleri büyütür
# sonuc = mesaj.capitalize() sadece baştaki harfi büyütür

# sonuc = "abc".islower() true ve false döndürü küçük harfmi

# sonuc = mesaj.strip()başta ve sonda boşlukları yok eder 
# sonuc = mesaj.split() her kelimeyi boşluktan ayırıyor
# sonuc = mesaj.split()[0] yazdığın index numarasındaki kelimeyi alır

# sonuc = mesaj.index("akademi") yazdığın kelimenin harfin kaçıncı indexten başladığını gösterir
# sonuc = mesaj.startswith("a")true false döndürür bu harftenmi başlıyor
# sonuc = mesaj.endswith("u")true false döndürür bu harftenmi bitiyor

sonuc = mesaj.replace("python","c#") #bu kelimeyi bununla değiştir

print(sonuc)

# py string-methods.py