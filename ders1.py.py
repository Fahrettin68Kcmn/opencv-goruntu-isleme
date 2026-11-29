import cv2   #OpenCV kütüphanesi
import numpy as np #Matematiksel Matris kütüphanesi

YOL = "resim/renk2.gif"

gorsel = cv2.imread(YOL)

if gorsel is None:
    print("Görsel Dosyası Boş Geldi, Lütfen Ayarlamayı Yapın")
    gorsel = np.zeros((300, 400, 3), dtype=np.uint8)
    cv2.rectangle(gorsel, (50, 50), (350, 250), (0, 165, 255), -1) #turuncu
    cv2.circle(gorsel, (200, 150), 60, (0, 255, 0)) # yesil

# Resmin Künyesini elde etme

yukseklik, genislik, kanal = gorsel.shape

print("Gorselin Boyutları", gorsel.shape)
print("Gorselin Yuksekliği", yukseklik)
print("Gorselin Genisliği", genislik)
print("Gorselin Kanal", kanal)

cv2.imshow("1. Gorsel", gorsel)
cv2.waitKey(0)
cv2.destroyAllWindows()
