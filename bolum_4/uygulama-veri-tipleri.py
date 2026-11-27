# pi = 3.14

# r = float (input(" Yarı Çap: "))

# alan = pi * r ** 2
# cevre = 2 * pi * r

# print ("alan: " + str(alan))  
# print ("cevre: " + str(cevre))

mesafeKm = float (input ("km: "))
mesafeMil = float(mesafeKm) / 1.609344
mesafeMil = round (mesafeMil , 2)
print ("km: " + str(mesafeKm) +  "mil: " + str(mesafeMil))
