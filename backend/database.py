import firebase_admin
from firebase_admin import credentials, firestore
from datetime import datetime

# Load Firebase Key
cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)

db = firestore.client()


def mark_attendance(name):
    """
    Store attendance in Firestore Database
    """
    data = {
        "name": name,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    db.collection("attendance").add(data)

    print("Attendance Saved:", data)
    return True
