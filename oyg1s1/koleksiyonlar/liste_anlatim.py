a=5
isim="bilsem1234"
#boş liste(eleman/item olmayan liste)
l1=[]
l2=list()
#ilk değerli
l3=[3,4,9]#vigül elemanları/items ayırmaya yarar
#l3 e eleman/item ekleyelim
print(l3)
l3.append(45)
print("append sonrası:",l3)
print(l3[1],isim[3])
l3[2]=78
print(l3)

for hr in isim:
    print(hr)
for r in l3:
    print(r)

print(l3,len(l3),isim,len(isim))

#bir listeye eleman/item olarak herşey eklenebilir.
l4=[0,2.8,"bilsem",True,[253,220]]
print(len(l4),len(l4[4]))
print("****"*30)
for c in l4:
    print(c)
#len komutu sadece ama sadece koleksiyonların eleman/item sayısını verir.