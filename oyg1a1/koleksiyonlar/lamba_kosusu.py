# https://open.kattis.com/problems/lamppostrace

N=int(input())
giris=input()

#sayilar=[int(i) for i in giris.split(" ")]
sayilar=giris.split(" ")

# print(sayilar)
for i in range(N):
    sayilar[i]=int(sayilar[i])#mutable yani değiştirelebilir
# print(sayilar)