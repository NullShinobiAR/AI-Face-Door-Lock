import cv2
from deepface import DeepFace
import serial
import time

reference_img = "AR.jpeg"

# Replace 'COM3' with your Arduino port
arduino = serial.Serial('COM3', 9600, timeout=1)
time.sleep(2)  # Wait for Arduino to initialize

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Camera", frame)
    key = cv2.waitKey(1)

    if key == ord('s'):
        cv2.imwrite("captured.jpg", frame)

        try:
            result = DeepFace.verify(
                img1_path="captured.jpg",
                img2_path=reference_img,
                enforce_detection=False
            )

            if result.get("verified", False):
                print("Authorized Person\nWelcom back RAJA RAM👑\n")
                arduino.write(b'1')  # turn ON relay
                time.sleep(5)        # keep relay ON for 5 seconds
                arduino.write(b'0')  # turn OFF relay
            else:
                print("Unauthorized Person")
                arduino.write(b'0')  # ensure relay OFF

        except Exception as e:
            print("Error:", e)
            arduino.write(b'0')  # ensure relay OFF

    if key == 27:  # ESC to exit
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()