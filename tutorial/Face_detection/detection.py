import cv2

faces_cascade = cv2.CascadeClassifier("tutorial\Face_detection\haarcascade_frontalface_default.xml")
smile_cascade = cv2.CascadeClassifier("tutorial\Face_detection\haarcascade_smile.xml")
eyes_cascade = cv2.CascadeClassifier("tutorial\Face_detection\haarcascade_eye.xml")
eyes_glasses_cascade = cv2.CascadeClassifier("tutorial\Face_detection\haarcascade_eye_tree_eyeglasses.xml")

# starting video capturing

video = cv2.VideoCapture(0)

# checking the files is it running or not 

if faces_cascade.empty(): print("file is not running")
if smile_cascade.empty(): print("file is not running")
if eyes_cascade.empty(): print("file is not running")
if eyes_glasses_cascade.empty(): print("file is not running")


#loop for the True

while True:
    ret , frame = video.read()

    if not ret:
        print("video in not starting")

     # converting a vframe in to the Gray so that only one color channel form the RGB

    gray = cv2.cvtColor(frame , cv2.COLOR_BGR2GRAY)

    # faces detection from the file

    faces = faces_cascade.detectMultiScale(gray , 1.1 , 5 , minSize=(80,80))

  # faces detect thya to draw rectangle

    for(x,y,w,h) in faces:
        cv2.rectangle(frame , (x,y) , (x+w , y+h) ,(0,255,0) , 4)

    # for the eyes and the smile we need cut out only face 

        roi_gray = gray[y:y+h , x:x+w] # cut only the face
        roi_frame = frame[y:y+h , x:x+w]

    # detect eyes on the faces

        eyes = eyes_cascade.detectMultiScale(roi_gray , 1.2 , 3 , minSize=(50,50))
        cv2.putText(frame , "Glasses/Eyes_Detected" , (x,y-20) , cv2.FONT_HERSHEY_SIMPLEX , 0.8 , (0,255,0) , 3)    
            
        if len(eyes) == 0 :
          specks = eyes_glasses_cascade.detectMultiScale(roi_gray ,1.2,10 , minSize=(30,30)) 
          if len(specks) > 0:
            cv2.putText(frame ,"Eyes_Detected" , (x,y-40), cv2.FONT_HERSHEY_SIMPLEX , 0.8 , (0,255,0) , 4)
              
    # Detect_smile on the faces

        smile = smile_cascade.detectMultiScale(roi_gray , 1.3 , 5 , minSize=(25,24))
    
        if len(smile) > 0:
           cv2.putText(frame , "Smile_Detected" , (x,y-60) , cv2.FONT_HERSHEY_SIMPLEX , 0.8 , (0,255,0) , 4)

    # if the specks detectd on the face

        # specks = eyes_glasses_cascade.detectMultiScale(roi_gray ,1.2,10 , minSize=(30,30))

        # if len(specks) >0:
        #     cv2.putText(frame , "Glasses_Detected" , (x,y-20) , cv2.FONT_HERSHEY_SIMPLEX , 0.8 , (0,255,0) , 3)

    # disply should be out from the for loop 

    cv2.imshow("Face_Detector" , frame)
    # for the exit
    if cv2.waitKey(1) & 0xFF == ord("q"):
          break

video.release()
cv2.destroyAllWindows()



# scaleFactor → how much you zoom in/out on the crowd.

# minNeighbors → how many people must confirm “yes, that’s Krishn” before you believe it.

# minSize → you ignore toddlers or tiny toys that look like heads.