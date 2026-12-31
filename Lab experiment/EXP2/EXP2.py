import cv2

# Read the input image
img = cv2.imread(r"D:\College\sem3\COMPUTER VISION\Lab\sample.jpg")

# Check image
if img is None:
    print("Error: Image not found")
else:
    # Apply Gaussian Blur
    blur = cv2.GaussianBlur(img, (15, 15), 0)

    # Display images
    cv2.imshow("Original Image", img)
    cv2.imshow("Gaussian Blurred Image", blur)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
