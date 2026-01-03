import cv2

# for image loading

image = cv2.imread("krishn.png")

if image is None:
    print("error : iamge is not loaded")

else:
    print("you are ready to go")

#now displaying the image

display = cv2.imshow("hingu" , image)
cv2.waitKey(0)
cv2.destroyAllWindows()

#saving a image

success = cv2.imwrite("hingu.png",image)  # ama name lakhu ee name thi save thase


