# Todo: Temel kısım olarak ilk başta görüntüyü webcam'dan alıp graysclae ve blur uygulayacağız

import cv2
import numpy as np

def main():
    
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Webcam açılmadı.")
        return
    
    print("Webcam açıldı.")
    print("📹 İşlemler:")
    print("  - Sol üst: Orijinal görüntü")
    print("  - Sağ üst: Grayscale")
    print("  - Sol alt: Blur (Gaussian)")
    print("  - Sağ alt: Blur + Threshold")
    print("\n💡 Çıkmak için 'Q' tuşuna bas")

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Görüntü okunamadı.")
            break


        #Resmi küçült
        frame = cv2.resize(frame, (640, 480))
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        blurred = cv2.GaussianBlur(frame, (5, 5), 0)

        gray_blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        _, threshold = cv2.threshold(gray_blurred, 127, 255, cv2.THRESH_BINARY)

        #Görüntüleri yanyana göster
        top = np.hstack([frame, cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)])
        bottom = np.hstack([blurred, cv2.cvtColor(threshold, cv2.COLOR_GRAY2BGR)])
        combined = np.vstack([top, bottom])


        cv2.putText(combined, "Orijinal", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(combined, "Grayscale", (650, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(combined, "Blur", (10, 510), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(combined, "Threshold", (650, 510), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        #Ekranda göster
        cv2.imshow("Goruntu Islemleri", combined)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Çıkılıyor...")
            break


    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

