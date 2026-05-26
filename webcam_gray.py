import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("無法開啟攝影機。")
    raise SystemExit

while True:
    ok, frame = cap.read()

    if not ok:
        print("讀取攝影機畫面失敗。")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    cv2.imshow("webcam original", frame)
    cv2.imshow("webcam gray", gray)

    key = cv2.waitKey(1)
    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()