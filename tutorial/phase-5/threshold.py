import cv2
load = cv2.imread("tutorial\phase-5\image.jpg",cv2.IMREAD_GRAYSCALE)  # only for the black and white so that it takes only 1 color channel from the RGB


ret , thres = cv2.threshold(load,120,255,cv2.THRESH_BINARY)

cv2.imshow("og",load)
cv2.imshow("new",thres)
cv2.waitKey(0)
cv2.destroyAllWindows()

save = cv2.imwrite("thres.jpg",thres)


# every pixel whose below 120 will be black and above 120 will be white

#ret → the actual threshold value used.

# Usually, it’s just the same as the threshold you gave (120 in your case).

# It’s really useful when you use Otsu’s method (cv2.THRESH_OTSU), because OpenCV automatically calculates the "best" threshold for you and returns it in ret.

# thres → the new thresholded image (black/white).