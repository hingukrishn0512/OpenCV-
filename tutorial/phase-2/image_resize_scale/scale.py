import cv2

load = cv2.imread("tutorial\phase-2\image_resize_scale\saitama.jpg")   #direct badha functions na chalavo first of all read a image
#image resizing and scaling 
resize = cv2.resize(load,(300,300))

#original_image
display = cv2.imshow("OG_image",load)
cv2.waitKey(0)
cv2.destroyAllWindows()

#resized_image
display = cv2.imshow("resized_image",resize)
cv2.waitKey(0)
cv2.destroyAllWindows()

#save_image

save = cv2.imwrite("new_saitama.jpg",resize)
