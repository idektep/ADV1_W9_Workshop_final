import cv2
import matplotlib.pyplot as plt

# โหลดรูป
img = cv2.imread('image.jpg')

######## แปลงภาพเป็น Grayscale (ขาวดำ) ####################3##
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

plt.imshow(gray, cmap='gray')
plt.title('Gray Image')
plt.show()