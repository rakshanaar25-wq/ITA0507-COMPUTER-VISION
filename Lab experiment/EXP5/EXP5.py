import cv2
import matplotlib.pyplot as plt

# Read the input image
img = cv2.imread(r"D:\College\sem3\COMPUTER VISION\Lab\sample.jpg")

if img is None:
    print("Error: Image not found")
else:
    # Define colour channels
    colors = ('b', 'g', 'r')
    names = ('Blue', 'Green', 'Red')

    # Plot colour histograms
    plt.figure(figsize=(10, 5))

    for i in range(3):
        hist = cv2.calcHist([img], [i], None, [256], [0, 256])
        plt.plot(hist, color=colors[i], label=names[i])

    plt.title("RGB Colour Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Frequency")
    plt.xlim([0, 256])
    plt.legend()
    plt.grid()

    plt.show()

    cv2.imshow("Original Image", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
