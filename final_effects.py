import cv2

img = cv2.imread("input.jpg")

if img is None:
    print("讀不到圖片，請確認 input.jpg 是否存在。")
    raise SystemExit

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
small = cv2.resize(img, (0, 0), fx=0.5, fy=0.5)
flip = cv2.flip(img, 1)
bright = cv2.convertScaleAbs(img, alpha=1.2, beta=50)
blur = cv2.GaussianBlur(gray, (5, 5), 0)
edges = cv2.Canny(blur, 80, 160)
ret, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

cv2.imwrite("work_gray.jpg", gray)
cv2.imwrite("work_small.jpg", small)
cv2.imwrite("work_flip.jpg", flip)
cv2.imwrite("work_bright.jpg", bright)
cv2.imwrite("work_edges.jpg", edges)
cv2.imwrite("work_binary.jpg", binary)

print("完成！已輸出 6 張作品圖片。")