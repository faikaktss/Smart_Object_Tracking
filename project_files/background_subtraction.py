# Todo: Hareket Tespiti için bunu kullanacağz

import cv2
import numpy as np

def main():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Webcam açılmadı.")
        return
    
    print("Webcam açıldı.")
    print(" İşlem: Background Subtraction (MOG2)")
    print("  - İlk 30 frame: Arka plan öğreniliyor")
    print("  - Beyaz = Hareket eden nesne")
    print("  - Siyah = Arka plan")
    print("Çıkmak için 'Q' tuşuna bas")
    

    #  MOG2 arka plan çıkarıcı oluşturur
    backSub = cv2.createBackgroundSubtractorMOG2(detectShadows=True)

    frame_count = 0

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Görüntü okunamadı.")
            break

        frame_count += 1

        frame = cv2.resize(frame,(640,480))

        #Todo: Arka plan çıkarma burada yapılacak
        fgMask = backSub.apply(frame)

        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        fgMask = cv2.morphologyEx(fgMask, cv2.MORPH_OPEN, kernel)

         # Görüntüleri yanyana göster
        combined = np.hstack([frame, cv2.cvtColor(fgMask, cv2.COLOR_GRAY2BGR)])

        cv2.putText(combined, "Orijinal", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(combined, "Hareket (MOG2)", (650, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(combined, f" Frame: {frame_count}", (10, 470), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)


        if frame_count <= 30:
            cv2.putText(combined, "OGRENIYOR...", (300, 240), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        cv2.imshow("Background Subtraction", combined)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Çıkılıyor...")
            break
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()