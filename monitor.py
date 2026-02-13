import os
import time
import logging
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from config import LOG_FILE_PATH
from log_detector import detect_suspicious_activity
from email_alert import send_alert

# Setup logging
logging.basicConfig(
    filename="monitor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Use absolute path for logs
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGS_DIR = os.path.join(BASE_DIR, "logs")
LOG_FILE_PATH = os.path.join(LOGS_DIR, "sample.log")  # make sure file exists

# Define event handler
class LogHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if event.src_path == LOG_FILE_PATH:
            logging.info("Log file modified. Checking for threats...")
            suspicious = detect_suspicious_activity(LOG_FILE_PATH)

            if suspicious:
                body = "🚨 Suspicious Activity Detected:\n\n"
                for ip, count in suspicious:
                    body += f"IP: {ip} | Attempts: {count}\n"

                send_alert(
                    subject="Security Alert - Multiple Failed Logins",
                    body=body
                )

                logging.warning("Suspicious activity detected and alert sent.")
            else:
                logging.info("No suspicious activity found.")


if __name__ == "__main__":
    # Create Observer instance BEFORE using it
    event_handler = LogHandler()
    observer = Observer()  # ✅ Must create observer instance first
    observer.schedule(event_handler, path=LOGS_DIR, recursive=False)

    observer.start()
    print("Monitoring started...")

    try:
        while True:
            time.sleep(5)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()
