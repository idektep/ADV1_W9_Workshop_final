import cv2
import numpy as np

# อ่านภาพ
img = cv2.imread('image.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# แปลงเป็นภาพ Binary (ขาว-ดำ)
_, binary = cv2.threshold(gray, 1, 255, cv2.THRESH_BINARY)

# หา Contour
contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# วาด Contour
output = img.copy()
cv2.drawContours(output, contours, -1, (0, 255, 0), 2)  # สีเขียว

# แสดงภาพ
cv2.imshow('Flower Contour', output)
cv2.waitKey(0)
cv2.destroyAllWindows()