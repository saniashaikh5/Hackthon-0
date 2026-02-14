import os
import shutil
from datetime import datetime

def get_file_type(file_path):
    _, file_extension = os.path.splitext(file_path)
    return file_extension.lower()

def process_file(file_path):
    file_type = get_file_type(file_path)
    if file_type in ['.txt', '.md', '.csv', '.pdf']:
        # Placeholder for content extraction and summarization
        summary_content = f"Summary of {os.path.basename(file_path)}"
        
        summary_file_name = f"summary_{os.path.basename(file_path)}.md"
        # Ensure the summary file is created in the same directory as the original for now,
        # then moved together.
        temp_summary_file_path = os.path.join(os.path.dirname(file_path), summary_file_name)
        
        with open(temp_summary_file_path, 'w') as f:
            f.write(summary_content)
        
        shutil.move(file_path, 'AI_Employee_Vault/Done/')
        shutil.move(temp_summary_file_path, 'AI_Employee_Vault/Done/')
        
        log_action(f"Processed and moved '{os.path.basename(file_path)}' and its summary to Done.")
    else:
        shutil.move(file_path, 'AI_Employee_Vault/Needs_Action/')
        log_action(f"Moved unrecognized file '{os.path.basename(file_path)}' to Needs_Action.")

def log_action(action):
    with open('Dashboard.md', 'a') as f:
        f.write(f"[{datetime.now()}] {action}\n")

