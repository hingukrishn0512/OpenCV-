import cv2

# capture video

video = cv2.VideoCapture(0)

  # for getting height and width of the recording video

frame_width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))

# cv2.VideoWriter_fourcc(*'XVID') → defines the codec used for compression.
# "XVID" is a common codec

codec = cv2.VideoWriter_fourcc(*'XVID')
recorder = cv2.VideoWriter("my_video.avi" , codec , 40 , (frame_width,frame_height))

while True:
        
        success , image = video.read()

        if not success:
            break

        recorder.write(image)
        cv2.imshow("my_video",image)

        if cv2.waitKey(1) & 0xFF == ord('q'):
              break
        
video.release()
recorder.release()
