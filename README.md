# 🔐 AI Face Recognition Door Lock System

An AI-powered smart door lock system that uses **DeepFace** for facial recognition, **OpenCV** for real-time face detection, and **Arduino** to control an electronic door lock through a relay module.

The system continuously monitors the webcam, verifies the detected face against an authorized user's image, and unlocks the door only after multiple successful consecutive matches, improving security and reducing false positives.

---

## 🚀 Features

* 👤 Real-time face detection using OpenCV
* 🤖 Face verification using DeepFace
* 🔒 Arduino-controlled relay-based door locking system
* ✅ Multiple consecutive face verification for enhanced security
* ⏱ Cooldown timer to prevent repeated unlocking
* 📷 Live camera monitoring
* 🚫 Unauthorized access detection
* 🖥 Simple and easy-to-use interface

---

## 🛠 Technologies Used

### Software

* Python 3.x
* OpenCV
* DeepFace
* PySerial

### Hardware

* Arduino Uno
* Relay Module
* Electronic Door Lock / Solenoid Lock
* USB Webcam
* Jumper Wires
* Power Supply

---

## 📂 Project Structure

```
AI-Face-Door-Lock/
│
├── FaceRecognition.py
├── Arduino/
│   └── DoorLock.ino
├── images/
│   └── AR.jpeg
├── temp_face.jpg
├── requirements.txt
├── LICENSE
└── README.md
```

---

## ⚙ Working Principle

1. Capture live video from the webcam.
2. Detect faces using OpenCV Haar Cascade.
3. Extract the detected face.
4. Compare the detected face with the authorized reference image using DeepFace.
5. Require three consecutive successful matches.
6. Send serial command (`1`) to Arduino if verified.
7. Arduino activates the relay to unlock the door for 5 seconds.
8. If verification fails, Arduino receives (`0`) and keeps the door locked.

---

## 🔌 Hardware Connections

| Arduino | Relay Module |
| ------- | ------------ |
| D8      | IN           |
| 5V      | VCC          |
| GND     | GND          |

The relay controls the electronic door lock according to the serial commands received from the Python application.

---

## 📦 Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/AI-Face-Door-Lock.git

cd AI-Face-Door-Lock
```

### Install Dependencies

```bash
pip install opencv-python
pip install deepface
pip install pyserial
```

or

```bash
pip install -r requirements.txt
```

---

## ▶ Usage

1. Upload the Arduino sketch.
2. Connect the Arduino to your computer.
3. Update the COM port in the Python script.

```python
arduino = serial.Serial("COM3",9600)
```

4. Replace the reference image path with your own authorized user's face.

```python
reference_img = "images/AR.jpeg"
```

5. Run the program.

```bash
python FaceRecognition.py
```

---

## 🔐 Security Features

* Three consecutive successful face verifications required.
* 10-second unlock cooldown.
* Automatic relocking after 5 seconds.
* Unauthorized users remain locked out.
* Continuous live monitoring.

---

## 📈 Future Improvements

* Face registration for multiple users
* LCD/OLED status display
* Mobile application integration
* Firebase cloud database
* Attendance logging
* Email/SMS alert for unauthorized access
* RFID + Face Recognition dual authentication
* ESP32 Wi-Fi support
* Anti-spoofing (photo/video attack detection)
* Mask detection
* Liveness detection

---

## 📸 Demo

Add screenshots or a demonstration video here.

```
images/demo1.png
images/demo2.png
```

---

## 👨‍💻 Author

RAM A

Electronics and Communication Engineering (ECE)

Interested in:

* Embedded Systems
* Artificial Intelligence
* Computer Vision
* IoT
* Robotics

---

## ⭐ Support

If you found this project useful, please consider giving it a **Star ⭐** on GitHub.

Contributions, suggestions, and improvements are always welcome.


Linkedin profile 🔗:https://www.linkedin.com/in/ram-a-6550b3337/
