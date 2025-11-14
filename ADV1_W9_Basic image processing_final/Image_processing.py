import cv2
import matplotlib.pyplot as plt

# โหลดรูป
# img = cv2.imread('image.jpg')
img = cv2.imread('image.jpg')
cap = cv2.VideoCapture(1)       # เปิดกล้องจาก webcam


# แสดงผลแบบสีปกติ (BGR)
cv2.imshow('Original Image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()

######## แปลงภาพเป็น Grayscale (ขาวดำ) ######################

######## Threshold (เปลี่ยนเป็นภาพขาว-ดำ 0,1) #################

######## Edge Detection (ตรวจจับขอบวัตถุ) #####################

########## Morphology (แต่งขอบวัตถุ) ##########################

########### Contour Detection (หารูปร่างวัตถุ) ##################