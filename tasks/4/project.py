# choices for the shapes(circle,rectangle,line) , 
# image-resizing, flip , rotating , gausssinaeffect, meadin , sharpen
#  , shape-detection , face-detetion , eye-detection , smile-detection
# video saving , threshold m canny 


import cv2
import numpy as np

print("******welcome to the OpenCV World******\n")
           #done       done          done       done        done         done
choices = ['circle' , 'rectangle' , 'line' , 'flipping' , 'rotating' , 'text',
           #done             done                    done
           'resizing' , 'shape-detection' , 'face/eye/smile-detection' ,
              #done               done                done             done                 done           done
            'gaussian-effect' , 'median-effect' , 'sharpen-image' , 'threshold-image' , 'canny-image' , 'black and white']

print("we have this services shapes circle,\n" \
      "=> rectangle,line, resizing, flipping , rotating , \n" \
      "=> gaussian-effect, median-effect , sharpen-image, \n" \
      "=> shape-detection , face/eye/smile-detection , threshold and  canny  \n")


user_input = input("What Would You Like To Have : ")

if user_input in choices:

    if user_input == 'circle':
        print("***you have selected circle***")

        image_input =  str(input("enter your image location : "))

        radius_input = int(input("enter a radius for a circle  : "))

        reading_image = cv2.imread(image_input)


        (h,w)  = reading_image.shape[:2]   #height , width , color channel

        circle = cv2.circle(reading_image , (w//2 , h//2) , radius_input , (0,0,255) , 4)  # w then h

        display = cv2.imshow("circle_image" , circle)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

        cv2.imwrite("circle.jpg" , circle)

    
    if user_input == 'rectangle':

        print("***you have choosen rectangle***")

        user_input = str(input("enter the file location : "))

        print("Enter the coordinates for the rectangle")

        X1 = int(input("enter X1 coordinate : \n"))
        Y1 = int(input("enter Y1 coordinate : \n"))
        X2 = int(input("enter X2 coordinate : \n"))
        Y2 = int(input("enter Y2 coordinate : \n"))

        load = cv2.imread(user_input)



        rectangle = cv2.rectangle(load , (X1,Y1) , (X2,Y2) , (0,255,0) , 4 )

        display = cv2.imshow("rectangle_image" , rectangle )
        cv2.waitKey(0)
        cv2.destroyAllWindows()

        cv2.imwrite("rectangle.jpg" , rectangle)


    if user_input == 'line':
        print("***you have selected line***")

        image_input =  str(input("enter your image location : "))

        X1 = int(input("enter a  X1 for a line  : "))
        Y1 = int(input("enter a  Y1 for a line  : "))
        X2 = int(input("enter a  X2 for a line  : "))
        Y2 = int(input("enter a  Y2 for a line  : "))

        reading_image = cv2.imread(image_input)

        line = cv2.line(reading_image , (X1,Y1) , (X2,Y2) , (0,0,255) , 4)  # w then h

        display = cv2.imshow("line_image" , line)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

        cv2.imwrite("line.jpg" , line)

    if user_input == 'text':
        print("***you have selected text***")

        image_input =  str(input("enter your image location : "))
         
        string_input = input("enter your text here : ") 

        X1 = int(input("enter a X1 position for a text  : "))
        Y1 = int(input("enter a Y1 position for a text  : "))
        

        reading_image = cv2.imread(image_input)

        text = cv2.putText(reading_image ,string_input ,  (X1,Y1) , cv2.FONT_HERSHEY_SIMPLEX , 1.0 ,  (0,0,255) , 4)  # w then h

        display = cv2.imshow("text_image" , text)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

        cv2.imwrite("text.jpg" , text)

    if user_input == 'flipping':

        print("you have choosen flip a image")

        image_input =  input("enter image location : ")

        load = cv2.imread(image_input)

          #  flipCode: A flag that specifies how to flip the array:
          # 0: Flips the image around the x-axis (vertical flip).
          # Positive value (e.g., 1): Flips the image around the y-axis (horizontal flip).
          # Negative value (e.g., -1): Flips the image around both axes (vertical and horizontal flip).

        user_input = int(input("enter 1 for flipping a image above y-axis\nenter -1 for flipping"\
                               "image above x and y axis \nenter 0 for flipping image above x axis\n"))
        
        flip = cv2.flip(load , user_input)  

        cv2.imshow("flipped_image" , flip)

        cv2.waitKey(0)
        cv2.destroyAllWindows()

        cv2.imwrite("flipped_image.jpg" , flip)

    if user_input == 'rotating':

        print("you have choosen rotate a image")

        image_input =  input("enter image location : ")

        load = cv2.imread(image_input)

        rotate = cv2.rotate(load, cv2.ROTATE_90_CLOCKWISE)

        cv2.imshow("rotate_image" , rotate)

        cv2.waitKey(0)
        cv2.destroyAllWindows()

        cv2.imwrite("rotate_image.jpg" , rotate)

    if user_input == 'resizing':

        print("you have choosen image-resizing")

        image_input = input("enter the image location : ")

        read = cv2.imread(image_input)

        new_width = int(input("enter new width : "))
        new_height = int(input("enter new height : "))

        resize = cv2.resize(read , (new_width , new_height))
         
        cv2.imshow("resized_image" , resize)

        cv2.waitKey(0)
        cv2.destroyAllWindows()

        cv2.imwrite("resized_image.jpg" , resize)

    if user_input == "gaussian-effect":

        print("you have choosen image gaussian-effect")

        user_image = input("enter the image location : ")

        read = cv2.imread(user_image)
        
        k = int(input("enter the k-size eg. 5,15 only odd integers : "))

        sigmax = int(input("enter a value of sigma x , its for how much spread you want : "))
                  
        blurred = cv2.GaussianBlur(read ,(k,k) , sigmax) #sigmax and y provided when the kernal size is (0,0)  spread of blur

        cv2.imshow("blurred-image",blurred)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

        cv2.imwrite("gaussian-effect-image.jpg" , blurred)

    if user_input == "median-effect":
        #The median blur operation works by replacing each pixel's value with the
        # median value of its neighboring pixels within a defined kernel area. This means that instead
        # of averaging or weighting pixel values, it finds the middle value when all pixel values under the kernel are sorted.

        print("you have choosen image median-effect")

        user_image = input("enter the image location : ")

        read = cv2.imread(user_image) 

        k = int(input("enter the k-size eg. 5,15 only odd integers : "))

                        
        blurred = cv2.medianBlur(read , k )

        cv2.imshow("blurred-image",blurred)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

        cv2.imwrite("median-effect-image.jpg" , blurred)
         
       # For cv2.medianBlur, you provide a single integer for ksize. This is because the kernel is always square.
       # For cv2.blur or cv2.GaussianBlur, you can specify a tuple (kX, kY) to create a rectangular kernel. 

    if user_input == "sharpen-image":
        

        print("you have choosen image sharpen-image")

        user_image = input("enter the image location : ")

        read = cv2.imread(user_image) 

        # for the kernal value we gonna use matrix (numpy)

        kernal = np.array([[0,-1,0],
                           [-1,5,-1],  # 5 is gonna be the middle value and other are the surronudings pixels
                           [0,-1,0]])

                        
        sharpning = cv2.filter2D(read , -1 ,kernal)  #-1 for the depth of the og and sharpning wil be same

        cv2.imshow("sharpen-image",sharpning)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

        cv2.imwrite("sharpen-image-image.jpg" , sharpning)
    
    if user_input == "threshold-image":
        

        print("you have choosen image threshold-image")

        user_image = input("enter the image location : ")

        read = cv2.imread(user_image) 
                        
        ret , threshold = cv2.threshold(read , 100 , 200 , cv2.THRESH_BINARY )

        cv2.imshow("sharpen-image",threshold)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

        cv2.imwrite("threshold-image.jpg" , threshold)


    if user_input == "canny-image":
        

        print("you have choosen image canny-image")

        user_image = input("enter the image location : ")

        read = cv2.imread(user_image) 
                        
        image = cv2.Canny(read , 120 , 255)

        cv2.imshow("sharpen-image",image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

        cv2.imwrite("canny-image.jpg" , image)

    if user_input == "black and white":
        

        print("you have choosen image black and white")

        user_image = input("enter the image location : ")

        read = cv2.imread(user_image) 
        gray = cv2.cvtColor(read , cv2.COLOR_BGR2GRAY)
        ret,thres = cv2.threshold(gray , 120 , 255 , cv2.THRESH_BINARY)

        cv2.imshow("black_white-image",thres)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

        cv2.imwrite("black_white-image.jpg" , thres)

    if user_input == 'shape-detection':

        print("you have selected shape-detection")

        user_input = input("enter image location : ")

        load = cv2.imread(user_input)

        gray_scale = cv2.cvtColor(load , cv2.COLOR_BGR2GRAY)

        _,thres = cv2.threshold(gray_scale , 220 , 255 , cv2.THRESH_BINARY)

        contors,hierachy = cv2.findContours(thres , cv2.RETR_TREE , cv2.CHAIN_APPROX_SIMPLE)

        for cnt in contors:

            approx = cv2.approxPolyDP(cnt , 0.01*cv2.arcLength(cnt,True), True)

            length_approx = len(approx)

            if length_approx == 3:
                shape  = 'Triangle'

            elif length_approx == 4:
                shape  = 'rectangle or square'

            elif length_approx == 5:
                shape  = 'pentagon'

            elif length_approx == 6:
                shape  = 'hexagon'

            elif length_approx > 6:
                shape  = 'circle'

            cv2.drawContours(load , [approx] , 0 , (0,255,0) , 4)

            x = approx.ravel()[0]
            y = approx.ravel()[1] - 10

            cv2.putText(load , shape , (x,y) , cv2.FONT_HERSHEY_SIMPLEX , 1 , (0,255,0) , 4)

        
        cv2.imshow("shape-detected-image",load)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

        cv2.imwrite("shape-detected-image.jpg" , load)   

    if user_input == 'face/eye/smile-detection':


        print("you have choosen detetion of the face")
        faces_cascade = cv2.CascadeClassifier(r"tasks\4\haarcascade_frontalface_default.xml")
        smile_cascade = cv2.CascadeClassifier(r"tasks\4\haarcascade_smile.xml")
        eyes_cascade = cv2.CascadeClassifier(r"tasks\4\haarcascade_eye.xml")
        eyes_glasses_cascade = cv2.CascadeClassifier(r"tasks\4\haarcascade_eye_tree_eyeglasses.xml")

        video = cv2.VideoCapture(0)

        if faces_cascade.empty(): print("file is empty")
        if smile_cascade.empty(): print("file is empty")
        if eyes_cascade.empty(): print("file is empty")
        if eyes_glasses_cascade.empty(): print("file is empty")

        while True:

            ret , frame  = video.read()

            if not ret:
                print("something went wrong")

            gray = cv2.cvtColor(frame , cv2.COLOR_RGB2GRAY)

            faces = faces_cascade.detectMultiScale(gray , 1.1 , 5 , minSize=(80,80))

            for (x,y,w,h) in faces:
                cv2.rectangle(frame , (x,y) , (x+w,y+h) , (0,255,0) , 4)

                roi_gray = gray[y:y+h , x:x+w] 
                roi_frame = frame[y:y+h , x:x+w]

                eyes = eyes_cascade.detectMultiScale(roi_gray , 1.2 , 3 , minSize=(37,37))

                cv2.putText(frame , "eyes" , (x,y-20) , cv2.FONT_HERSHEY_SIMPLEX , 0.8 , (0,255,0) , 4)
  
                if len(eyes) == 0:
                 specks = eyes_glasses_cascade.detectMultiScale(roi_gray , 1.2 , 4 , minSize=(45,45))
                 if len(specks) > 0:
                   cv2.putText(frame , "glasses" , (x,y-40) , cv2.FONT_HERSHEY_SIMPLEX , 0.8 , (0,255,0) , 4)


                smile = smile_cascade.detectMultiScale(roi_gray , 1.3 , 6 , minSize=(30,29))

                if len(smile) > 0 :
                   cv2.putText(frame , "smile" , (x , y-50) , cv2.FONT_HERSHEY_SIMPLEX , 0.8 ,(0,255,0) , 4)

            cv2.imshow("Face-detector" , frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        video.release()
        cv2.destroyAllWindows()

    