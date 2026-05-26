import cv2

img = cv2.imread("input.jpg")

if img is None:
    print("讀不到圖片，請確認 input.jpg 是否存在。")
    raise SystemExit

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# alpha 控制對比，beta 控制亮度
brighter = cv2.convertScaleAbs(img, alpha=1.2, beta=40)
stronger_contrast = cv2.convertScaleAbs(img, alpha=1.8, beta=0)

cv2.imwrite("output_gray.jpg", gray)
cv2.imwrite("output_hsv.jpg", hsv)
cv2.imwrite("output_brighter.jpg", brighter)
cv2.imwrite("output_stronger_contrast.jpg", stronger_contrast)

cv2.imshow("gray", gray)
cv2.imshow("brighter", brighter)
cv2.imshow("stronger contrast", stronger_contrast)

cv2.waitKey(0)
cv2.destroyAllWindows()