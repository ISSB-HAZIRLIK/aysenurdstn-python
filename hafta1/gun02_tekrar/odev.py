ürün=input("Ürünün adı ?")
adet=int(input("Kaç adet ?"))
fiyat=float(input("Ürünün fiyatı ?"))
toplam=adet*fiyat
kdv=toplam*20/100
print("-"*30)
print("Ürün:",ürün)
print("Adet:",adet,"x",fiyat,"TL")
print("Ara toplam:",toplam,"TL")
print("Kdv(%20):",kdv,"TL")
print(f"Toplam:{toplam+kdv} TL")
print("-"*30)