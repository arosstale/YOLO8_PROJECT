import cv2
from ultralytics import YOLO
import time
from datetime import datetime
import winsound
import threading

from gesture_message import get_message, get_gesture_name


class GestureAlertSystem:

    def __init__(self, model_path):
        self.model = YOLO(model_path)

        self.last_alert_time = {}
        self.alert_cooldown = 5

    def play_alert(self, gesture_id):

        if gesture_id == 0:
            for _ in range(3):
                winsound.Beep(1000, 300)
                time.sleep(0.1)
        else:
            winsound.Beep(800, 500)

    def log_alert(self, gesture_name):

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open("patient_alerts.log", "a") as f:
            f.write(f"{timestamp} - ALERT: {gesture_name}\n")

    def should_alert(self, gesture_id):

        current_time = time.time()

        if gesture_id not in self.last_alert_time:
            return True

        return (current_time - self.last_alert_time[gesture_id]) > self.alert_cooldown

    def send_alert(self, gesture_id):

        if self.should_alert(gesture_id):

            gesture_name = get_gesture_name(gesture_id)

            self.last_alert_time[gesture_id] = time.time()

            print("\n" + "="*50)
            print(f"🚨 ALERT: Patient needs - {gesture_name}")
            print(f"Time: {datetime.now().strftime('%H:%M:%S')}")
            print("="*50 + "\n")

            self.log_alert(gesture_name)

            threading.Thread(target=self.play_alert, args=(gesture_id,)).start()

    def run(self):

        cap = cv2.VideoCapture(0)

        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

        print("Hand Gesture Detection System Started")
        print("Press 'q' to quit\n")

        while True:

            ret, frame = cap.read()

            if not ret:
                break

            results = self.model(frame, conf=0.5)

            for result in results:

                boxes = result.boxes

                for box in boxes:

                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    conf = float(box.conf[0])
                    cls = int(box.cls[0])

                    gesture_name = get_gesture_name(cls)
                    message = get_message(cls)

                    color = (0, 0, 255) if cls == 0 else (0, 255, 0)

                    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

                    label = f"{gesture_name}: {conf:.2f}"

                    cv2.putText(
                        frame,
                        label,
                        (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        color,
                        2,
                    )

                    cv2.putText(
                        frame,
                        message,
                        (10, 40),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        color,
                        2,
                    )

                    self.send_alert(cls)

            cv2.imshow("Patient Hand Gesture Monitor", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":

    model_path = "runs/detect/runs/detect/gesture_model/weights/best.pt"

    system = GestureAlertSystem(model_path)

    system.run()