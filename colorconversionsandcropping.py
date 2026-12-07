import cv2
import matplotlib.pyplot as plt
image = cv2.imread("example2.jpg")
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
plt.imshow(image_rgb)
plt.title("RGB image")
plt.show()
greyimage = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
plt.imshow(greyimage, cmap="gray")
plt.title("grayscale image")
plt.show()
cropimage = image[100:300, 200:400]
croprgb = cv2.cvtColor(cropimage, cv2.COLOR_BGR2RGB)
plt.imshow(croprgb)
plt.title("crop region")
plt.show()