#Premium üyelere ve 15 kg altılara ücretsiz bagaj hakkı tanıyan ama üstündekilere Ekstra 100 tl ücret ödeyen kod.
kg=float(input("Kabin bagajı ?"))
uye=input("Premıum üye misiniz?")
if kg <= 15 or uye=="evet":
    print("Ekstra ücret yok geçebilirsiniz.")
elif  kg > 15 or uye=="hayır":
    print("Ekstra 100 TL ücret ödemeniz gerekiyor.")    