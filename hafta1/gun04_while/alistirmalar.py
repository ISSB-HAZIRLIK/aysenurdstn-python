# 10 dan geriye 1 e kadar sayalım sayı 1 olduğunda Kalkış yazsın kodu.
a=10
while a >= 1 :
    print(a)
    a-=1 #her sayı bir azalır.
print("Kalkış!")   
print("-"*30)
#1 den 20 ye kadar olan sayıların toplamını yazdıran kod.
toplam=0
b=1
while b <=20:
    toplam+=b
    b+=1
print("Sayıların toplamı:",toplam)
print("-"*30)
#Sayı 0 girilene kadar sayı isteyen sayı 0 girilincede o ana kadar girilen sayıların toplamnı isteyen kodu.
toplam=0
while True:
    sayi=int(input("Sayı:"))
    if sayi==0: 
     break    
    toplam+=sayi
print("Toplam:",toplam)
print("-"*30)
#Bi şifre olsun  şifre "1234" şifreyi 3 kez yanlış girerseniz "Hesap kilitlendi"yazısıyla karşılaşalım kodu
giris=0
while giris < 3:
   sayi=int(input("Şifre:"))
   if sayi ==1234:
    break
   giris+=1
if  giris==3:
  print("Hesap kitlendi.")    
print("-"*30)
#2 den 20 ye kadar olan çift sayıları yazan kod.
sayi=2
while sayi <=20:
   print(sayi)
   sayi+=2
print("-"*30 )   
