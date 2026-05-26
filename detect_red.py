import cv2
import numpy as np

img = cv2.imread("input.jpg")

if img is None:
    print("讀不到圖片，請確認 input.jpg 是否存在。")
    raise SystemExit

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

lower_red_1 = np.array([0, 80, 80])
upper_red_1 = np.array([10, 255, 255])
lower_red_2 = np.array([170, 80, 80])
upper_red_2 = np.array([180, 255, 255])

mask_1 = cv2.inRange(hsv, lower_red_1, upper_red_1)
mask_2 = cv2.inRange(hsv, lower_red_2, upper_red_2)
mask = mask_1 + mask_2

result = cv2.bitwise_and(img, img, mask=mask)

cv2.imwrite("red_mask.jpg", mask)
cv2.imwrite("red_result.jpg", result)

cv2.imshow("red mask", mask)
cv2.imshow("red result", result)
cv2.waitKey(0)
cv2.destroyAllWindows()
