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
