import random
liste=[3,5,8]
#len komutu built-in function(dahili fonksiyondur)
#print komutuda dahili fonksiyondur.

print("merhaba.")
uz=len(liste)
print(uz,len(liste))
#random.choice() fonksiyonuda dahili fonksiyondur. fakat kullanılması için import edilmesi gerekir.
sec=random.choice(liste)
print(sec)

#pythonda çekirdek(kernel) ile gelen hazır modüller ve içeriğindeki sınıf/fonksiyonlara built-in(dahili) fonksiyon denir.
# bazen başkalarının yazdığı hazır modülleri de kullanırız. bunlar kullanıcı tanımlı hazır modüllerdir. Örneğin: opencv,sklearn, keras, pytorch ...

# bazı durumlarda kendimizin sürekli tekrar ettiğimiz kodları veya kodun daha rahat anlaşılması için belli kodları bir fonksiyon haline getiririz.
# bu fonksiyonlara kullanıcı tanımlı(user definition) fonksiyonlar denir.

#fonskiyonlar tanımlanır(definition) ve kullanılmak için çağırılır(call)

#çağırıldığında ekran a "merhaba" yazan fonksiyonu tanımla ve çağır.

#tanımlama
def merhaba_yaz():
    print("merhaba.")

#çağırma
merhaba_yaz()
merhaba_yaz()
merhaba_yaz()
#len komutunu uzunluk
def uzunluk(koleksiyon):
    #fonksiyondaki değişkenler sadece fonskiyonda tanımlıdır.
    uz=0
    for _ in koleksiyon:
        uz=uz+1
    return uz

uz2=uzunluk(liste)
print("benim:",uz2)