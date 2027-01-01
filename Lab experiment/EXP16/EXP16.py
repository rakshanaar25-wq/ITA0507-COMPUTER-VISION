import cv2

img = cv2.imread(r"D:\College\sem3\COMPUTER VISION\Lab\sample1.jpg")

if img is None:
    print("Error: Image not found")
else:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)

    abs_x = cv2.convertScaleAbs(sobel_x)
    abs_y = cv2.convertScaleAbs(sobel_y)

    result = cv2.addWeighted(abs_x, 0.5, abs_y, 0.5, 0)

    cv2.imshow("Original Image", img)
    cv2.imshow("Sobel X - Vertical Edges", abs_x)
    cv2.imshow("Sobel Y - Horizontal Edges", abs_y)
    cv2.imshow("Sobel Edge Detection", result)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
