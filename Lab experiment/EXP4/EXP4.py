import cv2
import matplotlib.pyplot as plt

# Read the input image
img = cv2.imread(r"D:\College\sem3\COMPUTER VISION\Lab\sample.jpg")

if img is None:
    print("Error: Image not found")
else:
    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Apply histogram equalization
    equalized = cv2.equalizeHist(gray)

    # Display original and equalized images
    cv2.imshow("Original Image", gray)
    cv2.imshow("Histogram Equalized Image", equalized)

    # Plot original histogram
    plt.figure(figsize=(10, 5))
    plt.hist(gray.ravel(), 256, [0, 256], color='blue')
    plt.title("Original Image Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Frequency")

    # Plot equalized histogram
    plt.figure(figsize=(10, 5))
    plt.hist(equalized.ravel(), 256, [0, 256], color='green')
    plt.title("Equalized Image Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Frequency")

    plt.show()

    cv2.waitKey(0)
    cv2.destroyAllWindows()
