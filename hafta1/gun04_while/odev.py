#Bankamatikte bakiye=1000 paran var.çıkış kodunu seçene kadar menü kendini tekrarlasın.
bakiye=1000
print("-"*30)
print("1-Bakiyeniz")
print("2-Para çek")
print("3-Para yatır")
print("4-Çıkış")
print("-"*30)
secim=int(input("Seçiminiz(1-4):"))
if secim == 1:
    print("Bakiyeniz:",bakiye)
elif secim == 2 : 
    a=float(input("Yatırmak istediğiniz miktarı giriniz:"))
    bakiye+=a
    print("Yeni bakiyeniz:",bakiye)
elif secim == 3 :
    b=float(input("Çekmek istediğiniz miktrarı giriniz:"))
    if b < bakiye:
     bakiye-=b
     print("Yeni bakiyeniz:",bakiye)
    else:
     print("Yetersiz bakiye")
elif secim ==4:
   print("İyi günler :) ")