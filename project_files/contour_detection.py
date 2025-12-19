# Todo:Hareket eden nesneleri bul ve bounding box çiz

import cv2
import numpy as np

def main():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Webcam açılmadı.")
        return
    
    print("Webcam açıldı.")
    print("İşlem: Contour Detection + Bounding Box")
    print("  - Yeşil kutular = Tespit edilen nesneler")
    print("  - Alan = Nesne büyüklüğü (piksel²)")
    print("\n Çıkmak için 'Q' tuşuna bas")

    # Todo: MOG2 oluştur
    backSub = cv2.createBackgroundSubtractorMOG2(detectShadows=True)

    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    frame_count = 0

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Görüntü okunamadı.")
            break

        frame_count += 1
        frame = cv2.resize(frame,(640,480))


        fgMask = backSub.apply(frame)
        fgMask = cv2.morphologyEx(fgMask, cv2.MORPH_OPEN, kernel)

        contorus , _ = cv2.findContours(fgMask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        # Todo: Nesne sayacı
        detected_objects = 0

        for contour in contorus:
            area = cv2.contourArea(contour)

            if area > 500:
                detected_objects += 1

                x,y,w,h = cv2.boundingRect(contour)

                cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 2)

                text = f"Obj {detected_objects} | Area: {int(area)}"
                cv2.putText(frame, text, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        cv2.putText(frame, f"Detected: {detected_objects}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(frame, f"Frame: {frame_count}", (10, 470), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

        cv2.imshow("Contour Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Çıkılıyor...")
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()