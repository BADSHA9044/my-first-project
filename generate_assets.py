import os
import time
from datetime import datetime, date
import cv2
from tkinter import Tk, messagebox
from tkinter.simpledialog import askstring
from pathlib import Path

# Import the project's DB connector (Student.py must expose connect_db)
try:
    from Student import connect_db
except Exception:
    raise ImportError("Couldn't import connect_db from Student.py. Make sure Student.py is in the same folder and defines connect_db.")

# Directory to save face photos
FACES_DIR = Path(__file__).parent / 'images' / 'faces'
FACES_DIR.mkdir(parents=True, exist_ok=True)

CASCADE_PATH = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
CONFIRM_FRAMES = 8


def ensure_attendance_table():
    sql = """
    CREATE TABLE IF NOT EXISTS attendance (
        id INT AUTO_INCREMENT PRIMARY KEY,
        sid VARCHAR(64),
        name VARCHAR(255),
        date DATE,
        time TIME,
        photo VARCHAR(255),
        UNIQUE KEY uniq_sid_date (sid, date)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
    """
    conn = connect_db()
    cur = conn.cursor()
    cur.execute(sql)
    conn.commit()
    conn.close()


def student_name_for_sid(sid):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT name FROM students WHERE sid=%s LIMIT 1", (sid,))
    r = cur.fetchone()
    conn.close()
    return r[0] if r else None


def already_marked_today(sid):
    today = date.today()
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM attendance WHERE sid=%s AND date=%s", (sid, today))
    r = cur.fetchone()
    conn.close()
    return (r and r[0] > 0)


def insert_attendance(sid, name, photo_path):
    now = datetime.now()
    try:
        conn = connect_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO attendance (sid, name, date, time, photo) VALUES (%s,%s,%s,%s,%s)",
            (sid, name, now.date(), now.time().replace(microsecond=0), str(photo_path)),
        )
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(' Failed to insert attendance:', e)
        return False


def run_capture(sid: str = None, on_result=None):
    """Open webcam and mark attendance when a face is detected.

    on_result: optional callback fn(success: bool, message: str). If provided, it will be
    called when the capture finishes or if an early exit occurs. Runs in the same thread
    as this function so callers should typically call run_capture from a background thread.
    """
    if not sid:
        print(" Waiting for Student ID input...")
        root = Tk()
        root.withdraw()
        sid = askstring("Student ID", "Enter your Student ID:", parent=root)
        root.destroy()  # <-- make sure window is fully closed
        if not sid:
            msg = "No Student ID entered. Aborting."
            print(msg)
            if on_result:
                try:
                    on_result(False, msg)
                except Exception:
                    pass
            return

    print(f"Student ID entered: {sid}")

    name = student_name_for_sid(sid) or ""
    if not name:
        print(f" Student ID {sid} not found in students table. Attendance will still be recorded with empty name.")

    #  FIX: create the table BEFORE checking attendance
    ensure_attendance_table()

    if already_marked_today(sid):
        msg = f"Attendance already marked today for {sid} ({name})."
        print(msg)
        if on_result:
            try:
                on_result(False, msg)
            except Exception:
                pass
        return

    print(" Opening camera...")
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print(" Cannot open webcam.")
        return

    time.sleep(1)  # give camera a moment to start
    cascade = cv2.CascadeClassifier(CASCADE_PATH)
    confirm = 0
    last_save = None
    print("Look at the camera. Hold still for 2–3 seconds to capture...")

    while True:
        ret, frame = cap.read()
        if not ret:
            print(" Failed to read frame from camera.")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(80, 80))

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        cv2.imshow('Attendance - Press q to quit', frame)

        if len(faces) > 0:
            confirm += 1
        else:
            confirm = 0

        if confirm >= CONFIRM_FRAMES:
            ts = datetime.now().strftime('%Y%m%d_%H%M%S')
            fname = f"{sid}_{ts}.jpg"
            fpath = FACES_DIR / fname
            (x, y, w, h) = sorted(faces, key=lambda r: r[2] * r[3], reverse=True)[0]
            face_img = frame[y:y+h, x:x+w]
            cv2.imwrite(str(fpath), face_img)
            print(f" Saved photo to {fpath}")
            success = insert_attendance(sid, name, fpath)
            if success:
                msg = f"Attendance marked successfully for {sid}."
                print(" Attendance marked successfully.")
                if on_result:
                    try:
                        on_result(True, msg)
                    except Exception:
                        pass
            else:
                msg = "Failed to mark attendance in database."
                print(msg)
                if on_result:
                    try:
                        on_result(False, msg)
                    except Exception:
                        pass
            last_save = fpath
            time.sleep(1)
            break

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    if last_save:
        print(" Done!")
    # If we reach the end without saving and no on_result was called, inform caller
    if not last_save and on_result:
        try:
            on_result(False, "Capture ended without saving a photo.")
        except Exception:
            pass


 
if __name__ == '__main__':
    run_capture()
