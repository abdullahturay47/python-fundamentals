customers = ["apoturay","ahmetyilmaz","cinarturan","yigitbilgi"]
order_totals = [12000,13000,5000,14000]

# 1-sadıkturan adına 5000 tl lik bağış yap 

customers.append('sadikturan')
order_totals.append(5000)

# 2- eklenen son siparişi siliniz 

customers.pop()
order_totals.pop()

# 3- tüm müşteriler için özet cümle yazdırın  
#    (usurname) isimli müşterinin sipariş toplamı .. liradır

sonuc=f"{customers[1]} isimli müşterinin sipariş topalamı {order_totals[1]} liradır"

# 4- müşterileri alfabetik olarak sıralayınız 

customers.sort()
order_totals.sort()

# 5-sipariş toplamalrını azalan şekilde sıralayınız
order_totals.sort()
order_totals.reverse()

# 6-en düşük sipariş hangisi

# sonuc = min(order_totals)

# 7-apoturay adlı kulannıcının kaç siparişi vardır
sonuc = customers.count('apoturay')

# 8-customers listesinden ahmetyilmaz silin
customers.remove("ahmetyilmaz")

# 9-listedeki tüm elemanları siliniz
# customers.clear()
# order_totals.clear()

# sonuc=customers
# sonuc=order_totals

# 10 - kullancıdan aldığınız kullanıcı adı ve sipariş toplamlarını listeye 

usurname = input('müşteri adı :')
toplam = input('toplam:')

customers.append(usurname)
order_totals.append(toplam)



print(order_totals)
print(customers)

