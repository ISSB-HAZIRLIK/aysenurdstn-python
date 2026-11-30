#Puanın hangi harfe denk geldiğini bulan algoritma.
puan=int(input("Kaç puan:"))
if puan<0 or puan>100:
    print("Geçersiz not girdiniz!")
elif puan >= 85:
    print("AA")
elif puan >= 70:
    print("BB")  
elif puan >= 50:
    print("CC")
else:
    print("FF")        
print("-"*30)         