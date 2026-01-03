import cv2
import numpy as np


img1 = np.zeros((300,300) , dtype='uint8')
img2 = np.zeros((300,300) , dtype='uint8')

cv2.circle(img1 , (200,250) , 100 , 255 , -1)

cv2.rectangle(img2 , (100,150) , (200,250) , 255 ,-1) 

#operations

bitwise_and = cv2.bitwise_and(img1,img2) # intersection
bitwise_or = cv2.bitwise_or(img1,img2)  #union
bitwise_not = cv2.bitwise_not(img1) # ulta black -> white , white -> black

cv2.imshow("circle" , img1)
cv2.imshow("rectangle" , img2)
cv2.imshow("and" , img2)
cv2.imshow("or" , img2)
cv2.imshow("not " , img2)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite("circle.jpg",img1)
cv2.imwrite("rectanglee.jpg",img2)
cv2.imwrite("and.jpg",bitwise_and)
cv2.imwrite("or.jpg",bitwise_or)
cv2.imwrite("not.jpg",bitwise_not)

