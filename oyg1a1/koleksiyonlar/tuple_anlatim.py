#demetler
a=(1,2,3)
#a[1]=80 #demet nesnesi tanımlandıktan sonra değiştielemez(immutable)
kirmizi=(255,0,0)
print(a[1]+kirmizi[0])

# demet listeye dönüşür, terside mümkün

l=list(a)
print(a)
print(l)
print(tuple(l))