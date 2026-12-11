# 3' e bölünen sayıların yerine "fizz",5'e bölünen sayıların yerine "Buzz"yazan ikisinede 
#bölünenlerin yerine "FizzBuzz" yazan kod.
for a in range(1,31):
   if a%15 ==0:
     print("FizzBuzz") 
   elif a%3 ==0:
     print("Fizz")
   elif a%5 ==0:
     print("Buzz")
print("*"*30)     
#Girilen sayının rakamlarını toplayan kod.
sayi=input("Bir sayı girin:")
toplam=0
for a in sayi:
  toplam+=int(a)
  print(toplam)
print("*"*30) 
 #?
#3 sayı isteyip en büyüğünü yazan kod ben bayrak mantığıyla yazdım.
sayibir=int(input("Sayı girin:"))
for b in range(2):
  sayiiki=int(input("Sayı girin:"))
if sayiiki>sayibir:
   sayibir=sayiiki
print("En büyük:",sayibir)     
print("*"*30)
#Yıldız merdiveni
a=int(input("Bir sayı girin:"))
for b in range(1,a+1):
  print("*"*b)
print("*"*30)         