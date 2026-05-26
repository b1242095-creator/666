import cv2


img = cv2.imread("input.jpg")

if img is None:
    print("Cannot read input.jpg")
    raise SystemExit

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)
edges = cv2.Canny(blur, 80, 160)

window_name = "Press z / x"
current = img

print("Press z: gray")
print("Press x: edges")
print("Press r: original")
print("Press q: quit")

while True:
    cv2.imshow(window_name, current)
    key = cv2.waitKey(1) & 0xFF

    if key == ord("z"):
        current = gray
        print("z key: show gray image")
    elif key == ord("x"):
        current = edges
        print("x key: show edge image")
    elif key == ord("r"):
        current = img
        print("r key: show original image")
    elif key == ord("q"):
        break

cv2.destroyAllWindows()
