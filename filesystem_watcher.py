import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from orchestrator import process_file

class NewFileHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            print(f"Detected new file: {event.src_path}") # Added for debugging
            process_file(event.src_path)

if __name__ == "__main__":
    path = "AI_Employee_Vault/Inbox"
    # Ensure the directory exists before starting the observer
    if not os.path.exists(path):
        os.makedirs(path)
        print(f"Created directory: {path}")

    event_handler = NewFileHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=False)
    observer.start()
    print(f"Monitoring directory: {path}") # Added for debugging
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("Observer stopped.") # Added for debugging
    observer.join()
