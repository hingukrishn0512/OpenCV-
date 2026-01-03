import cv2

# reading a image

reading = cv2.imread("tutorial\phase-2\image_rotating\image_flip.jpg")



#flipping a image
flipped = cv2.flip(reading,1)


#display
display = cv2.imshow("flipped_image",flipped)
cv2.waitKey(0)
cv2.destroyAllWindows()

#save
saving = cv2.imwrite("flipped_image.jpg",flipped)