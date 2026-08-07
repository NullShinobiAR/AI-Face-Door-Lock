import cv2
from deepface import DeepFace
import serial
import time

# Reference face
reference_img = r"C:\Users\RAJA RAM\Desktop\Face_Project\AR.jpeg"

# Arduino connection
arduino = serial.Serial('COM3', 9600, timeout=1)
time.sleep(2)

cap = cv2.VideoCapture(0)

# Face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

frame_count = 1  # start at 1 to prevent first-frame unlock
text = "Scanning..."
color = (0, 255, 255)  # yellow

# Security parameters
match_count = 0
required_matches = 3  # require 3 consecutive matches
last_unlock = 0
cooldown = 10  # seconds before next unlock

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    # Draw rectangles for detected faces
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)

    # Run verification every 30 frames
    if frame_count % 30 == 0 and len(faces) > 0:
        for (x, y, w, h) in faces:
            face_img = frame[y:y + h, x:x + w]
            cv2.imwrite("temp_face.jpg", face_img)

            try:
                result = DeepFace.verify(
                    img1_path="temp_face.jpg",
                    img2_path=reference_img,
                    enforce_detection=True  # ensures full face is detected
                )

                if result["verified"]:
                    match_count += 1

                    # Unlock only if consecutive matches and cooldown passed
                    if match_count >= required_matches and time.time() - last_unlock > cooldown:
                        text = "Access Granted"
                        color = (0, 255, 0)  # green

                        print("\nWelcome back chief")
                        print("RAJA RAM 👑")
                        print("-" * 30)

                        arduino.write(b'1')  # unlock
                        last_unlock = time.time()
                        match_count = 0

                else:
                    match_count = 0
                    text = "Access Denied"
                    color = (0, 0, 255)  # red
                    print("\nAccess Denied ⚠")
                    print("-" * 30)
                    arduino.write(b'0')

            except Exception as e:
                text = "Error"
                color = (0, 0, 255)
                print("Face detection error:", e)
                arduino.write(b'0')

    cv2.putText(frame, text, (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

    cv2.imshow("AI Face Door Lock", frame)

    if cv2.waitKey(1) == 27:  # ESC key
        break

cap.release()
cv2.destroyAllWindows()
