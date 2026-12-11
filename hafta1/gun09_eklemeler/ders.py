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
        elif a<sayi:
         print("Daha büyük bi sayı söyle")   
        elif a>sayi:
         print("Daha küçük bi sayı söyle")                   
    else:
     print("Lütfen sayı girin")