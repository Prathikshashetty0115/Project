print("PROGRAM STARTED")

import cv2
import pandas as pd
from datetime import datetime
import os

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

FILE_NAME = "attendance.csv"

if not os.path.exists(FILE_NAME):
    pd.DataFrame(columns=["Name", "Date", "Time"]).to_csv(FILE_NAME, index=False)

print("Press S to save attendance")
print("Press Q to quit")

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("ERROR: Camera not opening")
    input("Press Enter to exit...")
    exit()
else:
    print("Camera opened successfully")

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, "Face Detected", (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)

    cv2.imshow("Automated Attendance System", frame)

    key = cv2.waitKey(1)

    if key == ord('s') and len(faces) > 0:
        name = input("Enter Student Name: ")
        now = datetime.now()
        date = now.strftime("%d-%m-%Y")
        time = now.strftime("%H:%M:%S")

        df = pd.read_csv(FILE_NAME)
        if not ((df["Name"] == name) & (df["Date"] == date)).any():
            df.loc[len(df)] = [name, date, time]
            df.to_csv(FILE_NAME, index=False)
            print("Attendance saved")
        else:
            print("Already marked today")

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
