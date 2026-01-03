import cv2

dimesnsions = cv2.imread("krishn.png")

if dimesnsions is not None:
    print(dimesnsions.shape)   # shape is attribute / property 
         #it will give height , width , color channel

else:
    print("sorry")


# if color is black and white

grey = cv2.cvtColor(dimesnsions , cv2.COLOR_BGR2GRAY)

display = cv2.imshow("image",grey)
cv2.waitKey(0)
cv2.destroyAllWindows()