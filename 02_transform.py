import cv2

img = cv2.imread("input.jpg")

if img is None:
    print("讀不到圖片，請確認 input.jpg 是否存在。")
    raise SystemExit

flip_left_right = cv2.flip(img, 1)
flip_up_down = cv2.flip(img, 0)
small = cv2.resize(img, (0, 0), fx=0.5, fy=0.5)
rotate_90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

cv2.imwrite("output_flip_left_right.jpg", flip_left_right)
cv2.imwrite("output_flip_up_down.jpg", flip_up_down)
cv2.imwrite("output_small.jpg", small)
cv2.imwrite("output_rotate_90.jpg", rotate_90)

cv2.imshow("flip left right", flip_left_right)
cv2.imshow("small", small)

cv2.waitKey(0)
cv2.destroyAllWindows()