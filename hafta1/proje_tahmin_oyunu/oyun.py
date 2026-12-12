#Bu kodda bilgisayar ile bir oyun oynuyoruz bilgisayardan bizim için bir sayı tutmasını isteyip o saı hakkında tahminlerde bulunuyoruz.
import random
sayi=random.randint(1,100)
sayac=0
print("1 ile 100 arasından bir sayı tuttum.Bil bakalım!")
while True:
    a=int(input("Tahminin:"))
    sayac+=1
    if a<sayi:
     print("Daha büyük bir sayı söyle") 
    elif a>sayi:
     print("Daha küçük bir sayı söyle")
    elif a==sayi:
     print(f"Tebrikler {sayac}.denemede sayıyı buldun!")  
     break     