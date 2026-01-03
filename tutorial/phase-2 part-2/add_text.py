import cv2

load = cv2.imread("tutorial\phase-3\dog.jpg")

#for the centre of the circle


# circle on the face
line = cv2.putText(load,"Python" , (50,100) , cv2.FONT_HERSHEY_SIMPLEX , 3.0 ,(255,0,0) , 3 )



display = cv2.imshow("line_dog",line)
cv2.waitKey(0)
cv2.destroyAllWindows()

save = cv2.imwrite("line_dog.jpg" , line)