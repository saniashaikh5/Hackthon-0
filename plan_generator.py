import os
from pathlib import Path
import datetime

def generate_plan():
    """
    Reads files from the 'Needs_Action' directory, extracts basic information,
    and generates a structured 'Plan.md' file for each in the 'Plans' directory.
    """
    # Define paths using pathlib for Windows compatibility
    base_dir = Path('AI_Employee_Vault')
    needs_action_dir = base_dir / 'Needs_Action'
    plans_dir = base_dir / 'Plans'

    # Create the 'Plans' directory if it doesn't exist
    plans_dir.mkdir(exist_ok=True)

    # Process each file in the 'Needs_Action' directory
    for file_path in needs_action_dir.iterdir():
        if file_path.is_file():
            try:
                # 1. Read the file content
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()

                # 2. Extract basic info
                filename = file_path.name
                summary = content[:200]

                # 3. Generate the plan file content
                timestamp = datetime.datetime.now().isoformat()
                plan_content = f"""---
created: {timestamp}
status: pending
source_file: {filename}
---

# Execution Plan

## Objective
{summary}

## Steps
- [ ] Analyze request
- [ ] Prepare response
- [ ] Require approval if needed
- [ ] Mark complete
"""

                # 4. Create the 'Plan.md' file in the 'Plans' directory
                plan_filename = f"Plan_{filename}.md"
                plan_filepath = plans_dir / plan_filename
                with open(plan_filepath, 'w', encoding='utf-8') as f:
                    f.write(plan_content)

                print(f"Generated plan for {filename}")

            except Exception as e:
                print(f"Error processing {file_path.name}: {e}")

if __name__ == "__main__":
    generate_plan()
