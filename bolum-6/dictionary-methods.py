#Dictionary Metotları

yemekTarifi = {
    "yemekAdi": "döner",
    "yemekTarifi": "tarif açıklaması",
    "resim": "1.jpg"

}
# access items
sonuc = yemekTarifi["yemekAdi"]
sonuc = yemekTarifi.get("yemekAdi")
sonuc = yemekTarifi.keys()
sonuc = yemekTarifi.values()
sonuc = yemekTarifi.items()

# update items
# yemekTarifi["yemekAdi"]= "Mantı"
# yemekTarifi.update({"yemekAdi": "mantı"})
# yemekTarifi.update({"yemekAdi2": "mantı"})

# delete items
# yemekTarifi.pop("yemekAdi")
# yemekTarifi.popitem()
yemekTarifi.clear()

sonuc=yemekTarifi

print(sonuc)
