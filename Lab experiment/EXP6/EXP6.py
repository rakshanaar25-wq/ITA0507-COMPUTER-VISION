import cv2
import numpy as np

# Read the input image
img = cv2.imread(r"D:\College\sem3\COMPUTER VISION\Lab\sample.jpg")

if img is None:
    print("Error: Image not found")
else:
    # Create kernel
    kernel = np.ones((5, 5), np.uint8)

    # Apply erosion
    erosion = cv2.erode(img, kernel, iterations=1)

    # Display images
    cv2.imshow("Original Image", img)
    cv2.imshow("Eroded Image", erosion)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
