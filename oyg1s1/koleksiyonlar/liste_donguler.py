liste=[3,6,9,255,35]

print("for i in liste")
for i in liste:    
    sayi=i*i-i
    print("test:",i,sayi)
    #i=25
print("liste",liste)
print("for k in range(len(liste))")
for k in range(len(liste)):#range(5) --> 0 1 2 3 4 
    print(k,"-->",liste[k])

print("while dd<len(liste)")
dd=0

while dd<len(liste):
    print(dd,"-->",liste[dd])
    dd=dd+1

