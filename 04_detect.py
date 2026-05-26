import cv2

img = cv2.imread("input.jpg")

if img is None:
    print("讀不到圖片，請確認 input.jpg 是否存在。")
    raise SystemExit

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

ret, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)
edges = cv2.Canny(blur, 80, 160)

cv2.imwrite("output_binary.jpg", binary)
cv2.imwrite("output_edges.jpg", edges)

cv2.imshow("binary", binary)
cv2.imshow("edges", edges)

cv2.waitKey(0)
cv2.destroyAllWindows()