#lt isimli boş bir liste tanımlayınız
lt=[]

#adet değişkenine kullanıcının girdiği tam sayıyı aktarınız.
adet=int(input("adet:"))
# bir for döngüsünü adet kez döndürünüz
# her döngü adımında kullanıcıdan bir sayı alarak o sayıyı listeye ekleyiniz
for i in range(adet):
    m=int(input("sayi:"))
    lt.append(m)

# listedeki sayıların toplamını bulunuz.
toplam=0
for s in lt:
    toplam=toplam+s
print(toplam)
#2. yol
toplam=0
lt[0]=255
for i in range(len(lt)):#0 1 2 3 ... adet-1
    toplam=toplam+lt[i]
print(toplam)