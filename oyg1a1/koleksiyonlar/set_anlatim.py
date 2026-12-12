#küme
isim="abrakadabra"
l=list(isim)
print(l)
#isim değişleninde kaç farklı harf vardır.
k1=set(isim)
print(k1)
takim="galatasaray"
k2=set(takim)
print(k2,len(k2))
#birleşim kümesi k1 U k2
print(k1.union(k2))
#kesişim kümesi
print(k1.intersection(k2))

for e in k1:
    print(e)

#buş küme
k3=set()


