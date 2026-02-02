import cv2

webcam = cv2.VideoCapture(0)

while True:
    success, frame = webcam.read()
    frame = cv2.flip(frame, 1)
    cv2.imshow('Frame',frame)
    if(cv2.waitKey(1) == ord('q')):
        break

webcam.release()
cv2.destroyAllWindows()