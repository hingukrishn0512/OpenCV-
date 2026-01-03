import cv2
# reading image

image = cv2.imread("tutorial\phase-4\profile.jpg")

# now filtering

blurred_image = cv2.medianBlur(image , 13)

save = cv2.imwrite("median_image.jpg",blurred_image)

display = cv2.imshow("OG_image" , image)
cv2.waitKey(0)
cv2.destroyAllWindows()

display = cv2.imshow("my_image" , blurred_image)
cv2.waitKey(0)
cv2.destroyAllWindows()