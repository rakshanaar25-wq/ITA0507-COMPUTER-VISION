import cv2

# Read the video
cap = cv2.VideoCapture(
    r"D:\College\sem3\COMPUTER VISION\Lab\sample.mp4"
)

if not cap.isOpened():
    print("Error: Video not found")
else:
    # Normal speed
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Normal Speed", frame)

        if cv2.waitKey(30) & 0xFF == ord('q'):
            break

    # Slow motion
    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Slow Motion", frame)

        if cv2.waitKey(100) & 0xFF == ord('q'):
            break

    # Fast motion
    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Fast Motion", frame)

        if cv2.waitKey(10) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
