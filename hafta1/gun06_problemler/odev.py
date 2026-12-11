#Kullancıdan bir sayı iste o sayıya kadar olan asal sayıları yazdır ve kaç tane olduğunu yaz.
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
#?   