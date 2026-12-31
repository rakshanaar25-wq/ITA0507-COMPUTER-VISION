import cv2

# Read the input image
img = cv2.imread(r"D:\College\sem3\COMPUTER VISION\Lab\sample.jpg")

if img is None:
    print("Error: Image not found")
else:
    # Rotate image 90 degrees clockwise
    rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

    # Display images
    cv2.imshow("Original Image", img)
    cv2.imshow("90 Degree Clockwise Rotation", rotated)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
