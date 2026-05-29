import cv2

img1 = cv2.imread("bear.png")
# img2 = cv2.imread("monkey.png")

img = cv2.line(img1, (50,50), (100,100), (255,0,0), 9)
cv2.imshow("img1", img)
cv2.waitKey(0)

rec = cv2.rectangle(img1, (10, 10), (600, 400), (200, 40, 60), 1)
cv2.imshow("img2", rec)
cv2.waitKey(0)

cir = cv2.circle(img1, (300, 200), 100, (200, 240, 220), -1)
cv2.imshow("img3", cir)
cv2.waitKey(0)

font = cv2.FONT_HERSHEY_SCRIPT_SIMPLEX
text = cv2.putText(img1, "Hi", (308, 205), font, 3, (100, 46, 50), 9, cv2.LINE_AA)
cv2.imshow("img4", text)
cv2.waitKey(0)