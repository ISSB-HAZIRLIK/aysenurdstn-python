#1 den 10 a kadar sayıların karesini yazan kod.
for a in range(1,11):
    ust=a**2
    print(ust)
print("*"*30)
#Girilen sayının çarpım tablosunu veren kod.
sayi=int(input("Sayı girin:"))
for a in range(1,11):
    print(f"{sayi}x{a}={sayi*a}")
print("*"*30)
#1 ile 100 arasındaki 7 nin katları olan sayıları yazdır.
for b in range(0,101,7):
    print(b,end="\t")
print()
#Girilen kelimede kaç tane a harfi olduğunu sayan kod.
kelime=input("Kelime girin:")
sayac=0
for harf in kelime:
    if harf=="A" or harf =="a":
     sayac+=1
print(f"{kelime} kelimesinde {sayac} 'a harfi var.")
print("*"*30)
#Girilen notların ortalamasını bulan kod.
sayi=int(input("Kaç adet not giriceksiniz"))
sayac=0
for a in range(1,sayi+1):
   deger=float(input(f"{a} notu girin:"))
   sayac+=deger 
ortalama=sayac/sayi
print(f"Girilen {sayi} notun ortlaması: {ortalama}")   
print("*"*30)