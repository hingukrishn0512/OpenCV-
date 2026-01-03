import cv2

load = cv2.imread("tutorial\phase-3\dog.jpg")

#for the centre of the circle
(h,w) = load.shape[:2] 

# circle on the face
circle = cv2.circle(load,(w//2,h//2) , 300 ,(255,0,0) , 4)



display = cv2.imshow("dog_circle",circle)
cv2.waitKey(0)
cv2.destroyAllWindows()

save = cv2.imwrite("circle_dog.jpg" , circle)