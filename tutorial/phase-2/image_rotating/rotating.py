import cv2

# reading a image

read_image = cv2.imread("tutorial\phase-2\image_rotating\kanudo.png")

# size of image so that we can find a centre of a image

(h,w) = read_image.shape[:2]

centre = (w//2,h//2)
Matrix  = cv2.getRotationMatrix2D(centre,90,1.0)
#we cant directly run matirx so ..
roated_image = cv2.warpAffine(read_image,Matrix,(w,h))



display = cv2.imshow("rotated_image.jpg",roated_image)
cv2.waitKey(0)
cv2.destroyAllWindows()

#save
saving = cv2.imwrite("rotate_image.jpg",roated_image)