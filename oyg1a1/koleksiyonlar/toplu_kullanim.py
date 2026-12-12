"""
kaç öğrenci ekleyeceksin:3
1. öğrenci adı:serkan
not1:30
not2:40
not3:55
2. öğrenci adı:hasan
not1:30
not2:40
not3:55
3. öğrenci adı:hüseyin
not1:30
not2:40
not3:55
"""

notlar=dict()
notlar["ali"]=[30,40,5]
adet=int(input("kaç öğrenci ekleyeceksin:"))

for i in range(1,adet+1):#3 ise 0 1 2
    isim=input(f"{i}. öğrenci adı:")
    l=list()
    for t in range(1,4):# 1 2 3
        nt=float(input(f"not{t}:"))
        l.append(nt)
    notlar[isim]=l

print(notlar)