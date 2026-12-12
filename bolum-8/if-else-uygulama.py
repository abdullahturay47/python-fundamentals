#1- Bir aracın yakıt tipine göre belirtilen bir mesafede ne kadar yakıt masrafı olduğunu hesaplayan uygulama yapınız

# benzin : 39.35
# dizel  : 41.71
# lpg    : 20.28

benzinFiyat = 39.35
dizelFiyat = 41.72
lpgFiyat = 20.28

toplamYakitUcreti = 0
ortalamaYakitTuketimi= float(input("100 km deki ortalama yakıt tüketimi: "))
gidilicekYol = float(input("Gidilen mesafe: "))
yakitTipi = input("yakıt tipi: ")

toplamYakitTuketimi = gidilicekYol * (ortalamaYakitTuketimi/ 100)

if(yakitTipi == "benzin"):
    toplamYakitUcreti = toplamYakitTuketimi * benzinFiyat
elif(yakitTipi == "dizel"):    
    toplamYakitUcreti = toplamYakitTuketimi * dizelFiyat
elif(yakitTipi == "lpg"):
    toplamYakitUcreti = toplamYakitTuketimi * benzinFiyat
else :
    print("yanlış yakıt tipi")  

if(toplamYakitUcreti !=0):
    print(toplamYakitUcreti)     

