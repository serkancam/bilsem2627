#sözlükler, anahtar:değer(key:valu-->k:v) çiftleri ile olutşrulur.
#sözlükte anahtarlar tekrar edemez. değerler edebilir.
#sözlüklere sıralı erişim yoktur(indis ile erişim yoktut)
#sözlüklerde anahtar değerler indis olarak kullanılır.

#boş sözlğk
bos_sz=dict()
#sınıftaki öğrencilerin boylarını, isim:boy çifti ile tutan sözlük tanımlayalım.

boy_sz={"eymen":165,"serkan":174,"ataberk":162,"atahan":171}

print(boy_sz)
print(boy_sz.keys())
print(boy_sz.values())
boy_sz["eymen"]=178
print(boy_sz["eymen"])
#yeni k:v çifti ekleme
boy_sz["selin"]=159
print(boy_sz)