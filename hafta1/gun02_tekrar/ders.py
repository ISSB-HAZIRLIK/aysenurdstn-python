#20 yıl sonra hangi yılda olduğumuzu hesaplayan kod
yil=int(input("Hangi yıldayız?"))
sonra=yil+20
print("Yirmi yıl sonra ",sonra ," yılında olacağız")
print(type(sonra))
print("*"*30)
#Arkadaşlarla gidilen yemekte kişibaşına düşen fiyat hesaplama
masa=str(input("Masa adı ?"))
kisi=int(input("Kaç kişisiniz ?"))
tutar=float(input("Hesap Tutarı: "))
toplam=tutar/kisi
print(f"Kişi başı {toplam} TL Ama servis ücretimiz var 40tl onla birlikte kişi başı {toplam+10} TL")
print(type(tutar))#float ondalıklı sayılarda kullanılır.
print("*"*30)