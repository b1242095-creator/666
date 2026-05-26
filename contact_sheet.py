import glob
import cv2
import numpy as np

files = glob.glob("images/*.jpg")[:12]

thumbs = []

for file in files:
    img = cv2.imread(file)

    if img is None:
        continue

    thumb = cv2.resize(img, (200, 150))
    thumbs.append(thumb)

if not thumbs:
    print("images 資料夾裡沒有可用的 jpg 圖片。")
    raise SystemExit

while len(thumbs) < 12:
    blank = np.full((150, 200, 3), 255, dtype=np.uint8)
    thumbs.append(blank)

rows = []

for i in range(0, 12, 4):
    row = np.hstack(thumbs[i:i + 4])
    rows.append(row)

sheet = np.vstack(rows)

cv2.imwrite("contact_sheet.jpg", sheet)
cv2.imshow("contact sheet", sheet)
cv2.waitKey(0)
cv2.destroyAllWindows()