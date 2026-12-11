#Girilen saının poztif negatif ya da sıfır olduğunu bulan kod.
sayı=int(input("Sayı:"))
if sayı<0:
    print("Sayı negatif!")
elif sayı>0:
    print("Sayı pozitif!")
elif sayı==0:
    print("Sayı sıfır!")
print("-"*30)
#Girilen sayı tek mi çift mi bulan kod.
sayı=int(input("Sayı:"))
if sayı%2==0:
    print("Sayı çift!")
elif sayı%2!=0:
    print("Sayı tek!")   
print("-"*30)
#Kullanıcı adı şifre doğru girildiğinde açılan sistem.
ad=input("Kullanıcı adı:")
sifre=input("Şifre:")
if ad=="admin"and sifre=="1234" :
    print("Giriş başarılı")
elif ad!="admin"or sifre!="1234":
    print("Hatalı")       
print("-"*30) 
#Günün haftasonu mu haftaiçi mi olduğunu bulan kod.  
gun=input("Hangi gün:")
if gun=="Cumartesi"or gun=="Pazar":
    print("Haftasonu!")
else:
    print("Haftaiçi!")    
print("-"*30)  
#Girilen ılın artık yıl mı  hesaplayan kod.
yil=int(input("Hangi yıl:"))
if (yil%4 ==0 and yil%100 != 0) or(yil%400==0):
    print("Artık yıl")
else:
    print("Artık yıl değil.")  
print("-"*30)        