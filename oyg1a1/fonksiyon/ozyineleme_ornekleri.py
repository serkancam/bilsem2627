def f(sayi):
    if sayi==0:
        return 0
    print(sayi)
    f(sayi-1)

def fib(x):
    if x<=2:
        return 1
    return fib(x-1)+fib(x-2)

def fakt(x):
    if x<=1:
        return 1
    return x*fakt(x-1)
f(3)
print(fib(5))
print(fakt(5))

#temel durum x<1 olacak ve fonksiyon cevap olarak: x+(x-1)+(x-2)+(x-3).....1 bu sonucu üretecek. yani fonksiyon 1 den x e kadar olan sayıların toplamını verecek.

def fk(x):
    #temel durum
    if x<=1:
        return 1
    #yinelenen durum
    return x+fk(x-1)


print(fakt(40))
# print(fib(50))
print(fk(30))
