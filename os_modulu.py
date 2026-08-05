
import os
dosya_yolu="veri.txt"
if os.path.exists(dosya_yolu):
    print(f"dosya daha once olusturulmus dosyanın ısmı:{dosya_yolu}")
else:
    print(f"dosya bulunamadı yenı dosya olusturuluyor ")
    with open(dosya_yolu,"w",encoding="utf-8") as f:
        f.write("merhaba python ")
        print("Dosya oluşturuldu ve içine 'merhaba python' yazıldı!")

with open(dosya_yolu, "r", encoding="utf-8") as f:
    icerik = f.read()
    print("Dosya İçeriği:", icerik)