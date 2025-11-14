import cv2
import matplotlib.pyplot as plt

# โหลดรูป
img = cv2.imread('image.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

######## Threshold (เปลี่ยนเป็นภาพขาว-ดำ 0,1) ##################

ret, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

plt.imshow(binary, cmap='gray')
plt.title('Binary Image')
plt.show()