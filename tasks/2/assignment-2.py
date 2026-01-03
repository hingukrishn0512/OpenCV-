import cv2

print("Hello Welcome in the Python World")

user_input  = input("please enter your image location : ")

user_image = cv2.imread(user_input)

print("what would you like to have")

print("press 1 for drawing line\n"
      "press 2 for drawing rectangle\n"
      "press 3 for drawing circle\n"
      "press 4 for drawing add text\n")



user_input = int(input("please enter your choice here  : "))

#this is for the line

if user_input == 1:


    print("you have choosen line so give me points fo drawing a line on a image")

    x = int(input("point 1 : "))
    y = int(input("point 2 : "))
    a = int(input("point 3 : "))
    b = int(input("point 4 : "))
   
    

    image_line =  cv2.line(user_image , (x,y) , (a,b) ,(255,0,0) , 4)

    display_line = cv2.imshow("lined_image",image_line)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    save_line = cv2.imwrite("lined_image.jpg" , image_line)

#this is for the rectangle

elif user_input == 2:


    print("you have choosen rectangle so give me points fo drawing a rectangle on a image")

    x = int(input("point 1 : "))
    y = int(input("point 2 : "))
    a = int(input("point 3 : "))
    b = int(input("point 4 : "))
    

    image_rectangle =  cv2.rectangle(user_image , (x,y) , (a,b) , (255,0,0) ,4 )
    
    display_line = cv2.imshow("image_rectangle",image_rectangle)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    save_line = cv2.imwrite("image_rectangle.jpg" , image_rectangle)

elif user_input == 3:


    print("you have choosen cricle so give me points fo drawing a circle on a image")

    print("enter the centre point")

    x = int(input("point 1 : "))
    y = int(input("point 2 : "))
    radius = int(input("radius : \n"))
    

    image_circle =  cv2.circle(user_image , (x,y) , radius ,(255,0,0) , 4)

    display_line = cv2.imshow("circle_image",image_circle)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    save_line = cv2.imwrite("circle_image.jpg" , image_circle)

elif user_input == 4:


    print("you have choosen text so give me points fo drawing a text on a image")

    x = int(input("point 1 : "))
    y = int(input("point 2 : "))
    
    add_text = input("add your text here : ")

    image_text =  cv2.putText(user_image ,f"{add_text}" ,(x ,y) ,cv2.FONT_HERSHEY_SIMPLEX, 1.0 , (255,0,0) , 4)

    display_line = cv2.imshow("text_image",image_text)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    save_line = cv2.imwrite("text_image.jpg" , image_text)