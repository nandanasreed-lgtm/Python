import cv2
image = cv2.imread("example.jpg")
greyimage = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
resizedimage = cv2.resize(greyimage, (224, 224))
cv2.imshow("processed image", resizedimage)
key = cv2.waitKey(0)
if key == ord("s"):
    cv2.imwrite("greyscale_resized_image.jpg", resizedimage)
    print("image save")
else:
    print("image not saved")
cv2.destroyAllWindows()