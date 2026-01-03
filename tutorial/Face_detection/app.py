import cv2

# Load Haar cascades
face_cascade = cv2.CascadeClassifier("tutorial/Face_detection/haarcascade_frontalface_default.xml")
smile_cascade = cv2.CascadeClassifier("tutorial/Face_detection/haarcascade_smile.xml")
eye_cascade = cv2.CascadeClassifier("tutorial/Face_detection/haarcascade_eye.xml")

# Check if cascades loaded
if face_cascade.empty(): print("❌ Face cascade not loaded")
if smile_cascade.empty(): print("❌ Smile cascade not loaded")
if eye_cascade.empty(): print("❌ Eye cascade not loaded")

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = face_cascade.detectMultiScale(gray, 1.1, 3, minSize=(80, 80))

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)

        roi_gray = gray[y:y+h, x:x+w] #cut out only face
        roi_color = frame[y:y+h, x:x+w]

        # Detect eyes
        eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 5, minSize=(30, 30))
        if len(eyes) > 0:
            cv2.putText(frame, "Eyes Detected", (x, y-40),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)

        # Detect smile
        smiles = smile_cascade.detectMultiScale(roi_gray, 1.7, 20, minSize=(30, 30))
        if len(smiles) > 0:
            cv2.putText(frame, "Smile Detected", (x, y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    # Show result
    cv2.imshow("Face Detector", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
