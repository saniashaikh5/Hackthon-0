import os
import shutil
import time
from pathlib import Path

# ====== CONFIG ======
VAULT_PATH = Path("AI_Employee_Vault")
INBOX_PATH = VAULT_PATH / "Inbox"
DONE_PATH = VAULT_PATH / "Done"

# Ensure Done folder exists
DONE_PATH.mkdir(parents=True, exist_ok=True)


def process_file(file_path):
    file_path = Path(file_path)

    print(f"Processing file: {file_path.name}")

    # ===== Create summary file =====
    summary_filename = f"summary_{file_path.name}.md"
    summary_path = INBOX_PATH / summary_filename

    summary_content = f"""---
original_file: {file_path.name}
processed_at: {time.strftime('%Y-%m-%d %H:%M:%S')}
status: completed
---

# File Summary

This file **{file_path.name}** was processed successfully.

"""

    summary_path.write_text(summary_content)
    print(f"Created summary: {summary_filename}")

    # ===== Move original file to Done safely =====
    destination = DONE_PATH / file_path.name

    try:
        # If file already exists in Done → delete it
        if destination.exists():
            destination.unlink()

        shutil.move(str(file_path), str(destination))
        print(f"Moved {file_path.name} to Done folder")

    except Exception as e:
        print(f"Error while moving file: {e}")
