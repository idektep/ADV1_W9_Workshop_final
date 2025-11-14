
import cv2
import matplotlib.pyplot as plt

# โหลดรูป
img = cv2.imread('image.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)



edges = cv2.Canny(gray, 50, 150)

plt.imshow(edges, cmap='gray')
plt.title('Edge Detection')
plt.show()