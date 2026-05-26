import cv2

img = cv2.imread("input.jpg")

if img is None:
    print("讀不到圖片，請確認 input.jpg 是否和程式放在同一個資料夾。")
    raise SystemExit

print("圖片尺寸:", img.shape)

cv2.imshow("Original Image", img)
cv2.imwrite("output_original.jpg", img)

cv2.waitKey(0)
cv2.destroyAllWindows()