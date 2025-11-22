import cv2

def scan_qr():
    detector = cv2.QRCodeDetector()
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        data, bbox, _ = detector.detectAndDecode(frame)

        if data:
            print("QR Scanned:", data)
            cap.release()
            return data

        cv2.imshow("QR Scanner", frame)
        if cv2.waitKey(1) == ord('q'):
            break
