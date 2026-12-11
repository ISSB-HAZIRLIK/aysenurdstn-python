#2 den 20 ye kadar olan  çift sayıları 20 dahil yazan kod:
for x in range(2,21,2):
    print(x)
print("*"*30)    
#10 dan 1'e kadar geriye doğru say(10 dahil):
for  a in range(10,0,-1):
    print(a)     
print("*"*30)
#1 den 10'a kadar her sayıyı 3 ile çarpıp yaz.
for b in range(1,11):
    carpi=b*3
    print(carpi)
print("*"*30)        
#kırmız,sarı,yeşil,mavi renkleri ekle ama döngü maviye gelince döngüden çık.
renkler=["kırmızı","sarı","yeşil","mavi"]
for c in renkler:
    if c =="mavi":
        break
    print(c)