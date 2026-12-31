import cv2

# Read the input image
img = cv2.imread("D:\College\sem3\COMPUTER VISION\Lab\sample.jpg")

# Check whether image is loaded
if img is None:
    print("Error: Image not found")
else:
    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Display original and grayscale images
    cv2.imshow("Original Image", img)
    cv2.imshow("Grayscale Image", gray)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
    



