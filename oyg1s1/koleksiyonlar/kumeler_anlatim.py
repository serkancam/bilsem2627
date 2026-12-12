# kümeler matematikteki kümler gibi tekrar etmeyen elemanlar/item ler içerir
# kümelere list/tuple da olduğu gibi sıralı(indis) olarak erişemeyiz.

#bos küme
km_bos1=set()
#başka koleksiyonlar kümeye dönüştürülebilir(list/tuple/str)
str1="karasal"
str2="aylin"
km1=set(str1)
km2=set(str2)
print(str1,km1)
print(str2,km2)

birlesim=km1.union(km2)
print("birleşim",birlesim)
kesisim=km1.intersection(km2)
print("keisşim",kesisim)
fark1=km1.difference(km2)
fark2=km2.difference(km1)
print("km1/km2",fark1)
print("km2/km1",fark2)
#eleman ekleme
km1.add("h")
km1.add("hakan")
km1.add(78)
km1.add("78")
print(km1)

km3={3,5,8,10,20,"ali",(2,5)}
#değişebilen içerkler küme elemanı olamaz(list,set,...)
print(km3)