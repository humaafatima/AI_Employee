# filesystem_watcher.py
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from pathlib import Path
import shutil
import time

VAULT = Path(__file__).parent
NEEDS_ACTION = VAULT / "Needs_Action"
INBOX = VAULT / "Inbox"

class DropFolderHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        source = Path(event.src_path)
        dest = NEEDS_ACTION / f"FILE_{source.name}"

        # Retry a few times in case the file is still being written/locked
        for attempt in range(5):
            try:
                shutil.copy2(source, dest)
                break
            except PermissionError:
                time.sleep(1)
        else:
            print(f"Could not copy {source.name} after retries, skipping.")
            return

        meta_path = dest.with_suffix(".md")
        meta_path.write_text(f"""---
type: file_drop
original_name: {source.name}
size: {source.stat().st_size}
---

New file dropped for processing.
""")
        print(f"Detected new file: {source.name} -> logged to Needs_Action")

if __name__ == "__main__":
    observer = Observer()
    observer.schedule(DropFolderHandler(), str(INBOX), recursive=False)
    observer.start()
    print(f"Watching {INBOX} ... (Ctrl+C to stop)")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()