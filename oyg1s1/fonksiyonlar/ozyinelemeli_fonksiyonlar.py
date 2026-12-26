# ozyinelemeli_fonksiyonlar.py
def f(sayi):
    if sayi < 0:
        return
    print(sayi)
    f(sayi - 1)


f(5)


def fib(sayi):
    if sayi <= 2:
        return 1
    return fib(sayi - 1) + fib(sayi - 2)


print(f"fib(8)->{fib(8)}")
print(f"fib(37)->{fib(7)}")


def fakt(sayi):
    if sayi < 2:
        return 1
    return sayi * fakt(sayi - 1)


print(f"fakt(5)->{fakt(5)}")
print(f"fakt(5)->{fakt(9)}")
print(f"fakt(308)->{fakt(308)}")


# girilen sayidan 1 e kadar(girilen sayı ve bir dahil) sayıların toplamını veren özyimelemeli fonksiyonu yazınız.
# toplam(7)-->28
# 1+2+3+4+5+6+7
def toplam(sayi):
    if sayi < 2:
        return 1
    return sayi + toplam(sayi - 1)


print(f"toplam(5)->{toplam(5)}")

# üç çözüm
# 1 tek formüllü, kapalı formüllü çözüm.(1 den n saysına kadar sayıların toplamı)
# 2 döngülü/iteratif çözümler.(fibonacci,faktoryel)
# 3 özyinelemeli çözümler.(kör arama algoritmaları-sezgisel algortimalar)


def collatz(sayi):
    i=1
    print(f"{sayi} için collatz adımları:")
    while sayi!=1:   
        if sayi % 2 == 0:
            sayi = sayi // 2
        else:
            sayi=sayi*3+1
        print(f"adim-{i}->{sayi}")
        i+=1
    print("="*12)

collatz(12)
collatz(1200)
collatz(1002)
collatz(456456)
collatz(640000)
collatz(2**20)
collatz(27)
collatz(837799)

print(f"fakt(308)->{fakt(308)}")