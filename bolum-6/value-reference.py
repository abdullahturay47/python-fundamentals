# value types
# x = 10
# y = 20

# x = y
# y = 30
# print(x, y)

# reference 

a = ["elma", "armut"]
b = ["elma", "armut"]

a = b  # adres kopyaladım
a[1] = "karpuz"
print(a,b)

#liste kopyalama
listeA = [10 ,20]
# listeB = listeA.copy()    # 1. yöntem
listeB =list(listeA)    # 2. yöntem

listeA[0] = 47

print(listeA, listeB)