import cv2

user_input = input("enter your image location here : ")

if user_input is None:
    print("please enter the image location first")

else:
    reading_image = cv2.imread(f"{user_input}")


choices = int(input("press 1 for saving a image \n press 2 for display a image : "))

if choices == 1:
    #save a image
    name_image = input("enter a name of image for saving : ")
    saving_image = cv2.imwrite(f"{name_image}",reading_image) 

    if saving_image:
        print("your image is saved successfully")

elif choices == 2:
    #displaying a image
    display_name = input("enter a name of image for saving : ")
    display = cv2.imshow("display_name",reading_image)

