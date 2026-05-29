import cv2 as cv

# 1
img1 = cv.imread("gorilla.png", 1)
img2 = cv.imread("orangemonkey.png", 1)
img3 = cv.addWeighted(img1, 0.7, img2, 0.3, 1)
cv.imshow("Refined img", img3)
cv.waitKey(0)

#5

image = cv.imread("gorilla.png")
image2 = cv.imread("bear.png")
print(image.shape)
print(image2.shape)

h1, w1 = image.shape[:2]
h2, w2 = image2.shape[:2]

if h1 != h2 or w1 != w2:
    img1 = cv.resize(image, (w2, h2))
    cv.imshow("Image final", img1)
    cv.imwrite("resizedimg.png", img1)
print(img1.shape, image2.shape)
weighted = cv.addWeighted(img1, 0.5, image2, 0.5, 0)
cv.imwrite("blended.png", weighted)
cv.imshow("Image final3", weighted)
cv.waitKey(0)

cv.destroyAllWindows()
