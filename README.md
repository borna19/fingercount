# ✋ Finger Count Detection Using Hand Tracking

## Project Overview

The **Finger Count Detection** project is a real-time computer vision application that detects a user's hand through a webcam and counts the number of fingers being held up. The system utilizes **OpenCV** for video processing and **MediaPipe** for accurate hand landmark detection, providing fast and reliable finger counting.

This project is built using **Python, Flask, OpenCV, MediaPipe, HTML, CSS, and JavaScript**, offering a simple web interface where users can view live webcam detection directly in their browser.

---

## Features

* 🎥 Real-Time Webcam Detection
* ✋ Accurate Hand Detection
* 🖐️ Live Finger Counting
* ⚡ Fast Hand Landmark Tracking
* 🌐 Flask Web Application
* 📱 Responsive User Interface
* 🎯 Multiple Hand Detection Support
* 💻 Browser-Based Live Streaming

---

## Technologies Used

* Python
* Flask
* OpenCV
* MediaPipe
* HTML5
* CSS3
* JavaScript

---

## Project Structure

```
FingerCount/

├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── app.py
├── hand_detector.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Installation Steps

## 1. Clone the Repository

```bash
git clone https://github.com/yourusername/fingercount.git

cd fingercount
```

---

## 2. Create a Virtual Environment

```bash
python -m venv venv
```

---

## 3. Activate the Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## 4. Install Required Packages

```bash
pip install -r requirements.txt
```

If you don't have a requirements.txt file, install the dependencies manually:

```bash
pip install flask
pip install opencv-python
pip install mediapipe
```

---

## 5. Run the Application

```bash
python app.py
```

---

## 6. Open Your Browser

```
http://127.0.0.1:5000
```

---

# Working Process

1. User opens the web application.
2. The webcam starts capturing live video.
3. OpenCV processes each video frame.
4. MediaPipe detects the user's hand.
5. Hand landmarks are identified.
6. The system determines which fingers are raised.
7. The total number of raised fingers is calculated.
8. The finger count is displayed live on the screen.

---

# Finger Detection Logic

* Detects up to two hands simultaneously.
* Identifies 21 hand landmarks using MediaPipe.
* Compares fingertip positions with lower joints.
* Determines whether each finger is open or closed.
* Calculates and displays the total finger count in real time.

---

# Applications

* Touchless Human-Computer Interaction
* Gesture-Based Control Systems
* Smart Classroom Demonstrations
* AI and Computer Vision Learning
* Interactive Gaming
* Robotics
* Sign Language Research
* Virtual Presentation Tools

---

# Future Enhancements

* Hand Gesture Recognition
* Volume Control Using Hand Gestures
* Brightness Control
* Virtual Mouse
* Virtual Drawing Board
* Gesture-Based Media Controller
* Sign Language Detection
* Object Interaction Using Gestures
* AI Gesture Classification
* Multi-Hand Gesture Recognition

---

# Screenshots

Add screenshots of your application here.

Example:

```
screenshots/

home.png

detection.png
```

---

# Requirements

```
Python 3.10+

Flask

OpenCV

MediaPipe
```

---

# Author

**Developed by:**
**Barnali Bhowmik**

---

# License

This project is created for educational and learning purposes. Feel free to modify and improve it as needed.

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub. It motivates me to build more exciting projects!
