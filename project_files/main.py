import cv2
import numpy as np

def calculate_centroid(contour):
    # Todo: Contour'un merkezini hesapla
    M = cv2.moments(contour)
    if M['m00'] == 0:
        return None
    cx = int(M['m10'] / M['m00'])
    cy = int(M['m01'] / M['m00'])
    return (cx, cy)

def distance(p1,p2):
    return np.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2)

def find_closest_centroid(new_centroid, previous_centroids, max_distance=50):
    #Todo: Yeni centroid'e en yakın eski centroid'i bul
    if not previous_centroids:
        return None
    
    min_dist = float('inf')
    closest_id = None

    for obj_id , prev_centroid in previous_centroids.items():
        dist = distance(new_centroid, prev_centroid)
        
        # Max_distance'tan yakın mı?
        if dist < min_dist and dist < max_distance:
            min_dist = dist
            closest_id = obj_id
    return closest_id


def main():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Webcam açılmadı!")
        return
    
    print("Webcam açıldı!")
    print("İşlem: Object Tracking")
    print("  - Yeşil kutular = Nesneler")
    print("  - Kırmızı noktalar = Merkez (centroid)")
    print("  - ID = Nesne numarası (sabit kalır)")
    print("\n Çıkmak için 'Q' tuşuna bas")


    backSub = cv2.createBackgroundSubtractorMOG2(detectShadows=True)

    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))

    objects = {}  # Todo: {ID: centroid}
    next_id = 1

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

        contours , _ = cv2.findContours(fgMask,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)

        new_centroids = {}

        for contour in contours:
            area = cv2.contourArea(contour)

            if area > 500:
                centroid = calculate_centroid(contour)
                if centroid is None:
                    continue

                closest_id = find_closest_centroid(centroid, objects,max_distance=50)

                if closest_id is not None:
                    new_centroids[closest_id] = centroid

                else:
                    new_centroids[next_id] = centroid
                    next_id += 1

                x,y,w,h = cv2.boundingRect(contour)
                cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 2)
                cv2.circle(frame, centroid, 5, (0,0,255), -1)

                #TODO: ID Etiketi
                obj_id = closest_id if closest_id is not None else next_id - 1
                cv2.putText(frame, f"ID: {obj_id}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        objects = new_centroids

        # Toplam nesne sayısını ekranda göster
        cv2.putText(frame, f"Objects: {len(objects)}", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(frame, f"Frame: {frame_count}", (10, 470), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        # Göster
        cv2.imshow("Object Tracking", frame)
        
        # Q tuşu
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("\n👋 Program sonlandırılıyor...")
            break
    
    cap.release()
    cv2.destroyAllWindows()
    print("✅ Tamam!")

if __name__ == "__main__":
    main()       