import cv2

# Load the cascade
face_cascade = cv2.CascadeClassifier(r"C:\Windows.old\Users\varsh\AppData\Local\Programs\Python\Python311\Lib\site-packages\cv2\data\haarcascade_frontalface_default.xml")

# Load the video
cap = cv2.VideoCapture(0)

while True:
    # Reading frame from video
    success, img = cap.read()

    # Check if the frame was read successfully
    if not success:
        print("Failed to read a frame from the camera.")
        break
    
    # Converting BGR image to GRAY image
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Detects the faces in input
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)

    # Drawing rectangles on detected faces
    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)

    # Showing output image
    cv2.imshow("output image", img)

    # Exiting the loop on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# To close the camera and windows after the loop
cap.release()
cv2.destroyAllWindows()
