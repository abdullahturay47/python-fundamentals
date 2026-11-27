#STRİNG CONCAT
ad = "sadık"
soyad = "turan"
yas = 40

# msj = ("my name is: " + ad + " " + soyad + " " + "I'm years old: " + str(yas))

#FORMAT STRİNG 

#msj = "my name is {} {}. I'm {} years old. ".format (ad,soyad,yas)
#msj = "my name is {0} {1}. I'm {2} years old. ".format (ad,soyad,yas)
#msj = "my name is {s} {a}. I'm {y} years old. ".format (a=ad,s=soyad,y=yas)

#F-STRİNG 

msj = F"my name is {ad} {soyad}. I'm {yas} years old. "


print(msj)