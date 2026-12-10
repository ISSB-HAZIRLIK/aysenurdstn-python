#Bu kodda sayıyı bilgisayardan değilde ben tuttup bilgisayara sordum.
import random
sayac=0
print("1 ile 100 arasından bir sayı tuttum.Bil bakalım!")
while True:
    sayi=random.randint(1,100)
    sayac+=1
    print("Tahminin:",sayi)
    if sayi<59:
     print("Daha büyük bir sayı söyle") 
    elif sayi>59:
     print("Daha küçük bir sayı söyle")
    elif sayi==59:
     print(f"Tebrikler {sayac}.denemede sayıyı buldun!")  
     break     