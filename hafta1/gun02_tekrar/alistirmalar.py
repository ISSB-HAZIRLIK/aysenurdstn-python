ad=input("Adın ne?")
sehir=input("Hangi şehirdesin?")
print(f"Merhaba ben {ad} {sehir} dan selamlar!")
print("*"*30)
#Bu kod 2027 de kaç yaşında olacağını hesaplar.
yil=int(input("Hangi yılda doğdun?"))
yas=2027-yil
print(f"2027 yılında {yas} yaşında olacaksın. ")
print("*"*30)
#Dikdörtgenin alanını ve çevresini hesaplayan kod.
uzun=float(input("Dikdörtgenin uzun kenarı kaç?"))
kısa=float(input("Dikdörtgenin kısa kenarı kaç?"))
print(f"Alan:{uzun*kısa} Çevresi:{2*(uzun+kısa)}")
print("*"*30)
#Verilen dakikanın kaç saat kaç dakika olduğunu hesaplar.
dk=int(input("Kaç dakika ?"))
saat=dk//60
dakika=dk%60
print(str(saat),"Saat",str(dakika),"Dakika") 
print("*"*30)
#Celsius'u Fahrenheit'a çeviren kod.
C=int(input("Kaç celsius?"))
F=(C*9/5)+32
print(str(C),"celsius",str(F),"fahrenheit'a eşittir.")
print("*"*30)