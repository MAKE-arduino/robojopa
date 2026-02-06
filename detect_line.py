import cv2
import numpy as np
import robo_ser as rs

#rs.init("COMX", 115200)

minh = 0
mins = 0
minv = 0
maxh = 255
maxs = 190
maxv = 90
controlx = 0.0

cap = cv2.VideoCapture(2)

def get_moments():
    maxc = max(contours, key=cv2.contourArea)  # находим наибольший контур
    moments = cv2.moments(maxc) # получаем моменты этого контура

    if moments["m00"] > 20: #  контуры с площадью меньше 20 пикселей не будут учитываться 
        cx = int(moments["m10"] / moments["m00"])  # находим координаты центра контура (найденного объекта) по x
        cy = int(moments["m01"] / moments["m00"])  # находим координаты центра контура (найденного объекта) по y
        
       
        cv2.circle(frame, (cx, cy), radius=20, color=(0, 255, 0), thickness=-1)
        controlX = 2 * (cx - width/2) / width
        controlX = round(controlX, 2)
        return controlX

def get_mask(frame):
    # Преобразование в HSV и размытие
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    hsv = cv2.blur(hsv, (5, 5))
   
    # Создание маски
    mask = cv2.inRange(hsv, (minh, mins, minv), (maxh, maxs, maxv))
    mask = cv2.erode(mask, (4, 4), iterations=3)
    mask = cv2.dilate(mask, (4, 4), iterations=3)
    return mask



while True:
    ret, frame = cap.read()
    frame2 = frame.copy()
    controlx = 0.0
    if not ret:
        break  

    height, width = frame.shape[0:2]

   
    mask = get_mask(frame)
    contours, hierarchy = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE) 
    
    if len(contours) > 0: controlx = get_moments()       
    else: print("error")

    cv2.imshow("Contours", frame)
    #rs.send_mess(f"dvt / {controlx}")

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
