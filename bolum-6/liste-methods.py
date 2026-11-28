# LİSTE METOTLARI 
# append()=sonuna eleman ekler
# clear = listedeki tüm elemanları siler
# count = listedeki tekrar sayısını döndürür
# index = aranan değerin listedeki ilk index numarasını döndürür
# insert = bir index konumuna ekler
# pop = belirtilen index numarasını siler 
# remove = belirtilen değeri listeden siler 
# reverse = liste elemanlarını tersten sıralar 
# sort = listedeki elemanları sayısal ve alfabetik sıralar 

sayılar = [4,6,8,2,5,47]
isimler = ['apo','şemsihan','meryem','ahmet']

# sonuc = min(sayılar)
# sonuc = min(isimler)
# sonuc = max(sayılar)
# sonuc = max(isimler)

# ekleme
# sayılar.append(3)
# isimler.append('turay')

# sayılar.insert(3,34)
# sayılar.insert(len(sayılar), 100)

# silme
# sayılar.pop()
# sayılar.pop(4)
# isimler.remove('apo')

# sıralama
# sayılar.sort()
# isimler.sort()
# sayılar.reverse()
# isimler.reverse()

# arama
sonuc = sayılar.index(2)

# sonuc = sayılar.count(2)
# sonuc = isimler.count('apo')


print(sonuc)