#liste her elemanı değiştirilebilir
lt=[10,20,30,40,50]
lt[2]=20
print(lt.index(20))#olmayan değer hata verir.
print(lt)
print(lt.count(20),"adet","20 var")
mylist = ['apple', 'banana', 'cherry']
mylist[1:2] = ['kiwi', 'mango']#['apple', 'kiwi', 'mango', 'cherry']
#mylist[1] = ['kiwi', 'mango']#['apple', ['kiwi', 'mango'], 'cherry']
print(mylist)


print(lt.pop())#50
print(lt)#[10, 20, 20, 40]
print(lt.pop(1))#20
print(lt)#[10, 20, 40]


#list comprehension

liste=[i*i for i in range(1,6)]
print(liste)
isimler=["ali","veli","ayşe"]
ilk_harfler=[i[0] for i in isimler]
print(ilk_harfler)