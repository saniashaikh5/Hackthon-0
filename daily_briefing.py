import datetime
from pathlib import Path
import os

def generate_daily_briefing():
    """
    Generates a daily AI Employee briefing Markdown file.
    Counts pending and completed tasks, and provides a summary.
    """
    base_vault_path = Path('AI_Employee_Vault')
    needs_action_dir = base_vault_path / 'Needs_Action'
    plans_dir = base_vault_path / 'Plans' # Although not directly counted, it's a monitored folder
    done_dir = base_vault_path / 'Done'
    briefings_dir = base_vault_path / 'Briefings'

    # Ensure the Briefings directory exists
    briefings_dir.mkdir(parents=True, exist_ok=True)

    # 1. Count Pending Tasks
    pending_tasks_count = 0
    if needs_action_dir.exists():
        pending_tasks_count = len(list(needs_action_dir.iterdir()))

    # 2. Count Completed Tasks Today
    completed_today_count = 0
    today = datetime.date.today()
    if done_dir.exists():
        for file_path in done_dir.iterdir():
            if file_path.is_file():
                # Get last modification date of the file
                mod_timestamp = datetime.datetime.fromtimestamp(file_path.stat().st_mtime)
                if mod_timestamp.date() == today:
                    completed_today_count += 1

    # 3. Generate AI-like Summary (placeholder)
    # In a real system, an LLM would generate a meaningful summary based on task details.
    summary_text = f"""
The AI system has processed its daily activities. There are currently {pending_tasks_count} tasks awaiting action.
Today, {completed_today_count} tasks were marked as completed. The system continues to
manage tasks efficiently, adapting to new inputs and ensuring workflow progression.
[Note: An advanced LLM would provide a richer, more contextual summary here,
analyzing the actual content of pending and completed tasks.]
"""
    summary_text = summary_text.strip()

    # 4. Generate the briefing file
    timestamp = datetime.datetime.now().isoformat()
    briefing_filename = f"{datetime.date.today().isoformat()}_Daily.md"
    briefing_filepath = briefings_dir / briefing_filename

    briefing_content = f"""---
generated: {timestamp}
---

# Daily AI Employee Report

## Pending Tasks
{pending_tasks_count}

## Completed Today
{completed_today_count}

## Summary
{summary_text}
"""

    try:
        with open(briefing_filepath, 'w', encoding='utf-8') as f:
            f.write(briefing_content)
        print(f"Generated daily briefing at '{briefing_filepath}'")
    except Exception as e:
        print(f"Error generating daily briefing: {e}")

if __name__ == "__main__":
    generate_daily_briefing()
