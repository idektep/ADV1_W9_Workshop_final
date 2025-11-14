import cv2
import numpy as np

# อ่านภาพ
img = cv2.imread('image3.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# หาเส้นขอบ
edges = cv2.Canny(gray, 50, 150)

# หา Contour
contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

for cnt in contours:
    # เช็คจำนวนมุม (approxPolyDP)
    epsilon = 0.02 * cv2.arcLength(cnt, True)
    approx = cv2.approxPolyDP(cnt, epsilon, True)
    
    # ถ้ามี 3 จุด = Pentagon
    if len(approx) == 5:
        cv2.drawContours(img, [approx], -1, (255, 0, 0), 2)
        
        # ใส่ Text
        x, y = approx[0][0]
        cv2.putText(img, 'Pentagon', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)

# แสดงผล
cv2.imshow('Result', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
