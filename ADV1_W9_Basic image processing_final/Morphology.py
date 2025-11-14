import cv2
import matplotlib.pyplot as plt

# โหลดรูป
img = cv2.imread('image.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
edges = cv2.Canny(gray, 50, 150)

########## Morphology (แต่งขอบวัตถุ) ##############################

kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5,5))

dilate = cv2.dilate(edges, kernel, iterations=1)
erode  = cv2.erode(edges, kernel, iterations=0)

plt.subplot(1,2,1)
plt.imshow(dilate, cmap='gray')
plt.title('Dilate')

plt.subplot(1,2,2)
plt.imshow(erode, cmap='gray')
plt.title('Erode')

plt.show()