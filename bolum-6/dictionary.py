# sehirler = ['Mardin', 'Muğla']
# plakalar = ['47', '48']

# # key - value
# print(plakalar[0],sehirler[0])
# print(plakalar[1],sehirler[1])

# print(plakalar[sehirler.index('Mardin')])
# print(plakalar[sehirler.index('Muğla')])

#Dictionary

plakalar = {
    'Mardin ': 47 ,
    'Muğla' : 48 , 
    'izmir' : 36
}

plakalar['izmir'] = 35

print(plakalar['izmir'])
print(plakalar['Mardin '])
print(plakalar['Muğla'])

