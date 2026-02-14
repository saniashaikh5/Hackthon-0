
import os
import sys
from datetime import datetime

# Add the parent directory of orchestrator.py to the system path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from orchestrator import process_file, log_action

# Define paths
inbox_dir = "AI_Employee_Vault/Inbox"
dummy_file_name = "test_document.txt"
dummy_file_path = os.path.join(inbox_dir, dummy_file_name)

# Ensure inbox directory exists
if not os.path.exists(inbox_dir):
    os.makedirs(inbox_dir)
    log_action(f"Created directory: {inbox_dir}")

# Create the dummy file
with open(dummy_file_path, "w") as f:
    f.write("This is a dummy document for testing the AI Employee Bronze Tier assistant.")
log_action(f"Created dummy file: {dummy_file_name} in {inbox_dir}")

# Run orchestrator on the dummy file
print(f"Processing {dummy_file_name} using orchestrator...")
process_file(dummy_file_path)
print("Orchestrator workflow demonstration complete.")

