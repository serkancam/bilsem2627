sck1=77
cel1=(sck1-32)*5/9

sck2=85
cel2=(sck2-32)*5/9

#bu işi yapan fonskiyonu tanımlayalım
#fonksiyonda işleme giren, işlem için gereken değerlere/tiplere parametre denir.
#fonksiyonlar hiç parametre almayacağı gibi çok fazla parametrede alabilir.

def fonksiyon(sck):
    cel=(sck-32)*5/9
    return cel

print(cel1)
print(fonksiyon(sck1))
print(cel2)
print(fonksiyon(sck2))

#ekrana 3 kere "merhaba" yazan fonksiyonu tanımlayıp(definition) çağırın(call)

def merhaba3():
    for i in range(3):
        print("merhaba")

merhaba3()
#ekrana parametre olarak aldığı sayı kadar merhaba yazan fonksiyonu tanımla ve çağır.

def merhaban(adet):
    for i in range(adet):
        print("merhaba")


merhaban(5)

#mesaj ve adet isminde 2 adet parametre alan ve ekrana mesaj değerini adet kez yazdıran fonksiyonu tanımlayıp çağırınız.

def selam_n(adet,mesaj):
    for i in range(adet):
        print(mesaj)

selam_n(5,"selamlar.")
selam_n(4,"halo")
#selam_n("hop",8)#"hop" argümanı adet parametresine aktarılır range(adet) kısmı hata verir.

# aldığı 3 sayı parametresinden büyük olanı bulup çağırıldığı yere o değeri döndüren fonksiyou tanımlayıp çağırınız.

def max_bul(s1,s2,s3):
    if s1>=s2 and s1>=s3:
        return s1
    elif s2>=s3 and s2>=s1:
        return s2
    elif s3>=s1 and s3>=s2:
        return s3


eb1=max_bul(3,783,9)
print(eb1)
print(max_bul(3,9,9))
print(max_bul(9,3,9))
print(max_bul(9,9,9))