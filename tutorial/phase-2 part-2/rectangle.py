import cv2

load = cv2.imread("tutorial\phase-3\dog.jpg")

rectangle = cv2.rectangle(load ,(100,100) , (500,500) , (0,255,0) , 4 )


#display
display = cv2.imshow("line",rectangle)
cv2.waitKey(0)
cv2.destroyAllWindows()

#save
save = cv2.imwrite("rectangle_image.jpg",rectangle)