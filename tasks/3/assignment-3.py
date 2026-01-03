import cv2

print("*** welcome to the video_capturing_applicaton ***")

user_input = int(input("press 1 for capturing video or fuck OFF: "))

if user_input == 1:

    camera = cv2.VideoCapture(0)
    # for saving a video file
    camera_width = int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
    camera_height= int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))

    codec = cv2.VideoWriter_fourcc(*'XVID')
    # for saving a video we need codec(compression type , hieght , width)
    recorder = cv2.VideoWriter("hingu.avi" , codec , 40 , (camera_width,camera_height))

    while True:
        success , image = camera.read()

        if  not success:
           break

        recorder.write(image) # save frames in to the recorder
        cv2.imshow("my_video" , image)

        # for extting
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

camera.release()
recorder.release()