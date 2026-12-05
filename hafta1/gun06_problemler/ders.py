# 1 ile 50 arasında 5 ile bölünen sayılaı sayan kod.
sayac=0
for a in range(1,51):
    if a % 5 ==0:
       sayac+=1
print(sayac) 
print("*"*30)
# 5 tane sayının arasından 0 olan varsa ekrana sıfır girildi yazan kod.
sıfırvar=False
for a in range(5):
  sayi=int(input("Sayı:"))
  if sayi ==0:
   sıfırvar=True
if sıfırvar:
 print("Sayıların içinde sıfır var.")
else:
 print("Sayıların içinde sıfır yok.")  
 print("*"*30)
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
#Girilen sayının faktöryelini bulan kod.
sayi=int(input("Sayi:"))
faktoriyel = 1
print(f"{sayi}! = ", end="")
for i in range(sayi, 0, -1):
    faktoriyel *= i
    if i > 1:
        print(f"{i} x ", end="")
    else:
        print(f"{i} = {faktoriyel}")  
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
#Kullancıdan bir sayı iste o sayıya kkadar olan asal sayıları yazdır ve kaç tae olduğunu yaz.
nsayisi=int(input("Lütfen bir sayı girin:"))
sayac=0
for c in range(2,nsayisi+1):
  for a in range(2,c):#burda 2'den başlamamızın sebebi asal sayılar 2 den başlar
    if c %a==0:
      break
  else:
      print(c,end="")
      sayac+=1
print(f"({sayac} tane)")      