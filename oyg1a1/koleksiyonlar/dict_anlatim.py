#sözlük
#k:v --> key:value çifti(anahtar:değer)
sz1=dict()
#indis numarası yoktur
sz1["a"]=20
sz1["b"]=30
print(sz1)
sz1["a"]=103#mutable-değiştirilebilir.

for s in sz1:#key(anahtar) değerleri gelir
    print(s,sz1[s])

print(sz1.values())
print(sz1.keys())

sz1[3]="merhmet"
print(sz1)
sz2={"ali":30,"veli":50,"ayşe":89}
print(sz2)


