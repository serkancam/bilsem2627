"""
örneğimizde bir sınıftaki öğrencilerin matematik dersinden aldıkları 3 not tutulacaktır.
her sınıf sayısı farklın olduğu için. program açılışta sınıftaki öğrenci sayısını sorarak. o kadar kez öğrenci adını ve 3 ders notunu soracaktır. verilerin tutulacağı sözlük yapısı aşağıdaki gibidir:

{
"eymen":[85,10,10],
"ali":[75,75,100],
.
.
.
}
"""
"""
Öğrenci sayısı:2

1. öğrenci adı:ali
1. öğreci 1. notu:75
1. öğrenci 2. notu:75
1. öğrenci 3. notu:85
1. öğrenci adı:veli
2. öğreci 1. notu:90
2. öğrenci 2. notu:70
2. öğrenci 3. notu:85
"""

adet=int(input("öğrenci sayısı:"))
sinif=dict()
for i in range(adet):#i:0 1 2 3 ... adet-1
    isim=input(f"{i+1}. öğrenci adı: ")   
    not1=float(input(f"{i+1}. öğrencinin 1. notu:"))
    not2=float(input(f"{i+1}. öğrencinin 2. notu:"))
    not3=float(input(f"{i+1}. öğrencinin 3. notu:"))
    notlar=[not1,not2,not3]
    sinif[isim]=notlar
print(sinif)


#ismi girilen öğrencinin not ortalamasını hesaplayan kodu yaz.