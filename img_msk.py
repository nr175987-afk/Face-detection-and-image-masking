import cv2

trainedfacemodel = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
img_to_msk = cv2.imread("cap.png")  
webcam = cv2.VideoCapture(0)

while True:
    success, frame = webcam.read()
    frame = cv2.flip(frame, 1)

    faces = trainedfacemodel.detectMultiScale(frame)

    for (x, y, w, h) in faces:
        cap_w = w
        cap_h = int(h * 0.7)

        cap_resize = cv2.resize(img_to_msk, (cap_w, cap_h))

        y1 = y - cap_h
        y2 = y
        x1 = x
        x2 = x + cap_w

        if y1 < 0:
            continue

        frame[y1:y2, x1:x2] = cap_resize

    cv2.imshow("Frame", frame)

    if cv2.waitKey(1) == ord('q'):
        break

webcam.release()
cv2.destroyAllWindows()