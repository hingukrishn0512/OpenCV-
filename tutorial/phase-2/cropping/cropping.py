import cv2

#reading image

load = cv2.imread("tutorial\phase-2\cropping\dog.jpg")

#cropping

cropped_image = load[300:500 ,300:500]  
#                    Y-axis ,  X-axis

# displaying a image

display = cv2.imshow("cropped_image",cropped_image)
cv2.waitKey()
cv2.destroyAllWindows()

# original_image

display = cv2.imshow("OG_image",load)
cv2.waitKey()
cv2.destroyAllWindows()

# save_cropped_image

saving = cv2.imwrite("cropped_image.jpg",cropped_image)