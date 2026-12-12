#listeye ara yerden eleman ekleme insert

listem=["muz","erik","elma"]
#1. indis e üzüm eklemek
listem.insert(1,"üzüm")#üzüm 1. indise eklenir ve erik ve sonrası sağa kayar
print("insert",listem)
#listeden eleman silme
#listem.remove("q")#olmayan eleman silinmek istenirse hata verir
listem.remove("elma")
print("elma silindi.",listem)
#append ile listeme karpuz, vişne, kiraz, üzüm ekleyin
listem.append("karpuz")
listem.append("vişne")
listem.append("kiraz")
listem.append("üzüm")
listem.append(input("meyve yaz:"))
print(listem)
#listedeki eleman sayma işlemi
#(eleman yoksa hata vermez, 0 değerini döndürür)
print("kaç üzüm",listem.count("üzüm"))
print("kaç kayısı",listem.count("kayısı"))
#listedeki eleman yerini bulma(aranan eleman yoksa hata verir.)
print("üzüm nerede",listem.index("üzüm"))#ilk bulunan sıradaki elemanın indisini
#listeden eleman silme(remove)/çekme(pop)
silinen=listem.pop()#son sıradaki elemanı siler ve geri döndürür
print(silinen,listem)
silinen2=listem.pop(3)
