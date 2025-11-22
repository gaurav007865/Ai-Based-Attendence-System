print("Starting application...")
from flask import Flask, jsonify
import cv2
from face_encoder import recognize_face
from liveness_detector import check_liveness
from database import mark_attendance
from generate_pdf import generate_pdf
from email_service import send_email
from datetime import datetime

app = Flask(__name__)

@app.route("/scan")
def scan():
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()

        name = recognize_face(frame)

        if name != "Unknown":
            face = frame
            if check_liveness(face):
                time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                mark_attendance(name)
                pdf_file = generate_pdf(name, time_now)
                send_email("student@gmail.com", pdf_file)

                cap.release()
                return jsonify({"status": "success", "name": name})

        cv2.imshow("Attendance System", frame)
        if cv2.waitKey(1) == ord('q'):
            break

    return jsonify({"status": "failed"})


# ⭐ ADD THIS PART ⭐
if __name__ == "__main__":
    app.run(debug=True)
