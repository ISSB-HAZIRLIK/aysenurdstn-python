import random
sayac=0
for a in range(10):
  zar=random.randint(1,6)
  print(zar)
  if zar==6:
   sayac+=1
print("6 Gelme sayısı:",sayac)#10 defa atılan zar da gelen 6 sayısını hesaplayan kod.
print("*"*30)
#100 defa atılan yazı turada kaç yazı kaç tura geldiğini hesapla.
import random
sayacbir=0
sayaciki=0
for a in range(100):
  para=random.randint(0,1)
  if para ==0:
    sayacbir+=1
  else:
    sayaciki+=1
print("Yazı sayacı:",sayacbir)
print("Tura sayacı:",sayaciki)  
print("*"*30)
#6 Haneli rastgele doğrulama kodu üreten kod.  
import random
kod=random.randint(100000,999999)
print("Sms doğrulama kodunuz:",kod)  
print("*"*30)
#iki zar ayanı geldiğinde yazdıran kod.
import random
sayac=0
while True:
  zarbir=random.randint(1,6)
  zariki=random.randint(1,6)
  sayac+=1
  if zarbir==zariki:
    break
print(sayac,".denemede iki zar aynı geldi.")  
print("*"*30)
