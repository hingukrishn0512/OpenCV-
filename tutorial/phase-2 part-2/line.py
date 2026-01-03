import cv2

#load

load = cv2.imread("tutorial\phase-3\dog.jpg")

#drawing a line

line_image = cv2.line(load,(100,100) , (100,500) , (255,0,0) , 4)
# this for the mutliple line done by me

line_image_2 = cv2.line(load,(500,100) ,(500,500),(255,0,0) , 4)

line_image_3 = cv2.line(load,(100,500) ,(500,500),(255,0,0) , 4)

line_image_4 = cv2.line(load,(100,100) ,(500,100),(255,0,0) , 4)


#display
display = cv2.imshow("line",line_image_3)
cv2.waitKey(0)
cv2.destroyAllWindows()

#save
save = cv2.imwrite("lined_image.jpg",line_image_3)