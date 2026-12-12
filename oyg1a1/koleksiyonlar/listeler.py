#boş liste
l1=[]
l2=list()
l3=[3,"ali",True,4.8,78]
#iki boyutlu liste
resim=[[0,255,255],[0,0,255]]#2 satır, 3 sütun 2*3 lük liste

l2.append("bilsem")
print(l2)
kisi_sayisi=int(input("kaç kişisiniz:"))

for i in range(kisi_sayisi):
    isim=input("isim:")
    l2.append(isim)
print(l2)
l2.insert(1,"mahmut")
print(l2)

