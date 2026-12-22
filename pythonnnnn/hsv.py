import cv2

image = cv2.imread("image.jpeg")

# Convert BGR to HSV
image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

valueofhue = 30


hue = image[:, :, 0]


hue = (hue + valueofhue) % 180


image[:, :, 0] = hue

imagefinal = cv2.cvtColor(image, cv2.COLOR_HSV2BGR)

# Display
cv2.imshow("Original", image)
cv2.imshow("Final", imagefinal)

cv2.waitKey(0)
cv2.destroyAllWindows()