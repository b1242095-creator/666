import cv2
from datetime import datetime

camera_id = 0
cap = cv2.VideoCapture(camera_id)

if not cap.isOpened():
    print("無法開啟攝影機，請嘗試把 camera_id 改成 1 或 2。")
    raise SystemExit

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

print("按空白鍵拍照，按 q 離開。")

while True:
    ok, frame = cap.read()

    if not ok:
        print("讀取攝影機畫面失敗。")
        break

    cv2.imshow("USB camera", frame)

    key = cv2.waitKey(1)

    if key == ord("q"):
        break

    if key == 32:
        filename = datetime.now().strftime("capture_%Y%m%d_%H%M%S.jpg")
        cv2.imwrite(filename, frame)
        print("已儲存:", filename)

cap.release()
cv2.destroyAllWindows()