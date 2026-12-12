"""
adet giriniz:3
1. ismi gir:ali
2. ismi gir: veli
3. ismi gir: ayşe
["ali","veli","ayşe"]
"""
adet=int(input("adet:"))
l=[]
for i in range(1,adet+1):
    ad=input(f"{i} isim:")
    l.append(ad)

print(l)