import cv2

img = cv2.imread("input.jpg")

if img is None:
    print("讀不到圖片，請確認 input.jpg 是否存在。")
    raise SystemExit

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)
scan = cv2.adaptiveThreshold(
    blur,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    11,
    2
)

cv2.imwrite("document_scan_effect.jpg", scan)
cv2.imshow("document scan effect", scan)
cv2.waitKey(0)
cv2.destroyAllWindows()