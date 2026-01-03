import cv2
# Edge detection works better on grayscale because it only needs intensity changes, not colors.
load = cv2.imread("tutorial\phase-5\image.jpg",cv2.IMREAD_GRAYSCALE)  # only for the black and white so that it takes only 1 color channel from the RGB

canny = cv2.Canny(load , 50 , 150)
                #src   lower   higher

cv2.imshow("og",load)
cv2.imshow("new",canny)
cv2.waitKey(0)
cv2.destroyAllWindows()

save = cv2.imwrite("kmkk.jpg",canny)

# 50 = ignore very small changes
# 150 = definitely keep big changes
# between 50–150 = keep only if touching a strong edge