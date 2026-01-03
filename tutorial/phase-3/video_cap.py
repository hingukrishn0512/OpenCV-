import cv2

#capture a video 

cap = cv2.VideoCapture(0)  # 0 = our laptop webcame and if 1 so external webcame


#reading frames

while True:
    ret , frame = cap.read()  #ret is boolean (true if frame is read)

# if false then break

    if not ret:
        print("could not read frames")
        break

    cv2.imshow("videos frames",frame)

# now for the qutting 
#& 0xFF → ensures compatibility across OS (Windows/Linux)
#ord('q') → ASCII code for q
                    #heak mask
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("quitting...")
        break

# closing video

cap.release()
cv2.destroyAllWindows()