import random
sayi=random.randint(1,100)
sayac=0
print("1 ile 100 arası bir sayı tuttum.Bil bakalım!")
while True:
    harf=input("Tahminin:")
    if harf.isdigit():
        a=int(harf)
        sayac+=1
        if a==sayi:
         print(f"Tebrikler {sayac}.denemede buldunuz.")   
         break 
        elif sayac >= 7:
         print(f"Kaybettin sayı {sayi}'di")
         break                                      
        elif a<sayi:
         print("Daha büyük bi sayı söyle")   
        elif a>sayi:
         print("Daha küçük bi sayı söyle")                          
    else:
     print("Lütfen sayı girin")
#Burda 1. koşuldaki gibi eğer 7 deneme yaparsa oyunu kaybeden bir kod ekledik.     
print("*"*30)     
#?
print("1-Kolay (1-50,10 hak)")
print("2-Orta (1-100,7 hak)")
print("3-Zor (1-1000,10 hak)")
int(input("Seçimin:"))
import random
sayi=random.randint(1,100)
sayac=0
print("1 ile 100 arası bir sayı tuttum.Bil bakalım!.")
while True:
    harf=input("Tahminin:")
    if harf.isdigit():
        a=int(harf)
        sayac+=1
        if a==sayi:
         print(f"Tebrikler {sayac}.denemede buldunuz.")   
         break 
        elif sayac == 7:
         print(f"Kaybettin sayı {sayi}'di")
         break                                      
        elif a<sayi:
         print("Daha büyük bi sayı söyle")   
        elif a>sayi:
         print("Daha küçük bi sayı söyle")                          
    else:
     print("Lütfen sayı girin")
    b= input("Tekrar oynamak ister misin?(evet/hayır)") 
    if  b!="evet":
     print("Oyun bitti görüşürüz!")#Burda hayır ise sonlandırmaya çalıştım ama kodum ilerlemiyor biyerde hata mı var? 
    break