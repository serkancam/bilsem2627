dmt1=(30,20,15)
#bu koleksiyon bir demttir. nereden anladık, çünkü ilk sarmalayn parantez türü yay parantez. 
# demetlere eleman/item tanımlnadıktan sonra eklenemez/çıkarılamaz/değiştirilemez
print(dmt1[0])
# dmt1[1]=78
#demetler değiştirilemez listelerdir.
#boş demet oluşturmak mantıklı değildir.
#bazen bir listeyi veya herhangi bie koleksiyonu listeye çevirmemiz gerekebilir.
l1=[3,8,9]
dmt2=tuple(l1)
print(l1,dmt2)
dmt3=(10,20,20,30,20,40,50)
print(dmt3.count(20))
print(dmt3.index(20))
red=(255,0,0)
renk2=(20,200,120)