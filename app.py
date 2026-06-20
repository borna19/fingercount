from flask import Flask, render_template, Response
import cv2

from hand_detector import HandDetector

app = Flask(__name__)

camera = cv2.VideoCapture(0)

detector = HandDetector()

def generate_frames():

    while True:

        success, frame = camera.read()

        if not success:
            break

        frame = cv2.flip(frame, 1)

        frame, total_fingers = detector.count_fingers(frame)

        cv2.putText(
            frame,
            f'Finger Count: {total_fingers}',
            (20, 60),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.5,
            (0, 255, 0),
            3
        )

        ret, buffer = cv2.imencode('.jpg', frame)

        frame = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n' +
            frame +
            b'\r\n'
        )

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video')
def video():
    return Response(
        generate_frames(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )

if __name__ == "__main__":
    app.run(debug=True)