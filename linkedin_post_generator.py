import hashlib
import datetime
from pathlib import Path

def generate_linkedin_post_content(task_content: str) -> str:
    """
    Simulates the generation of a professional LinkedIn post from task content.
    In a real-world scenario, an advanced AI/LLM would be used here.
    """
    # Extract a summary or key points from the task_content.
    # For this simulation, we'll just use the first few lines and
    # indicate where an LLM would do real work.
    first_lines = "\n".join(task_content.splitlines()[:3]) if task_content else "No content provided."

    post_template = f"""
Just completed a significant task related to: "{first_lines.strip()}..."

This work involved achieving key objectives and delivering valuable outcomes. Excited to share insights and contribute to ongoing progress in this area.

#TaskCompletion #ProjectManagement #ProfessionalDevelopment #Innovation

[In a real AI Employee system, an advanced LLM would generate a more tailored and engaging post here,
analyzing the task_content for specific achievements, keywords, and audience relevance.]
"""
    return post_template.strip()

def linkedin_post_generator():
    """
    Reads completed tasks from the 'Done' folder, generates professional LinkedIn draft posts,
    and saves them in the 'Social_Drafts' folder. Avoids processing duplicates.
    """
    base_vault_path = Path('AI_Employee_Vault')
    done_dir = base_vault_path / 'Done'
    social_drafts_dir = base_vault_path / 'Social_Drafts'
    processed_files_log = base_vault_path / 'processed_linkedin_posts.log'

    # Ensure directories exist
    done_dir.mkdir(parents=True, exist_ok=True)
    social_drafts_dir.mkdir(parents=True, exist_ok=True)

    # Load already processed files
    processed_files = set()
    if processed_files_log.exists():
        with open(processed_files_log, 'r', encoding='utf-8') as f:
            for line in f:
                processed_files.add(line.strip())

    for file_path in done_dir.iterdir():
        if file_path.is_file():
            filename = file_path.name

            if filename in processed_files:
                print(f"Skipping '{filename}': Already processed for LinkedIn post.")
                continue

            try:
                # Read content of the completed task
                with open(file_path, 'r', encoding='utf-8') as f:
                    task_content = f.read()

                # Generate LinkedIn post content (simulated)
                linkedin_content = generate_linkedin_post_content(task_content)

                # Prepare draft file content
                timestamp = datetime.datetime.now().isoformat()
                draft_content = f"""---
type: linkedin_draft
created: {timestamp}
status: pending_approval
---

{linkedin_content}
"""
                # Generate a shorter, unique draft filename to avoid path length issues
                # Take a truncated version of the original filename and append a hash for uniqueness
                original_filename_base = file_path.stem # Filename without extension
                filename_hash = hashlib.sha256(filename.encode()).hexdigest()[:8] # First 8 chars of SHA256 hash
                truncated_filename = original_filename_base[:50] # Take first 50 characters for readability

                draft_filename = f"linkedin_draft_{truncated_filename}_{filename_hash}.md"
                draft_filepath = social_drafts_dir / draft_filename
                with open(draft_filepath, 'w', encoding='utf-8') as f:
                    f.write(draft_content)

                print(f"Generated LinkedIn draft for '{filename}' at '{draft_filepath}'")

                # Mark file as processed
                with open(processed_files_log, 'a', encoding='utf-8') as f:
                    f.write(f"{filename}\n")
                processed_files.add(filename)

            except Exception as e:
                print(f"Error processing '{filename}': {e}")

if __name__ == "__main__":
    linkedin_post_generator()
