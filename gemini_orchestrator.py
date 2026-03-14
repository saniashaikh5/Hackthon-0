import time
import logging
import subprocess
import datetime
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Configure logging
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(message)s',
                    datefmt='%Y-%m-%d %H:%M:%S')

class GeminiOrchestratorHandler(FileSystemEventHandler):
    def __init__(self, base_vault_path):
        super().__init__()
        self.base_vault_path = Path(base_vault_path)
        self.needs_action_dir = self.base_vault_path / 'Needs_Action'
        self.plans_dir = self.base_vault_path / 'Plans'

        # Ensure Plans directory exists
        self.plans_dir.mkdir(parents=True, exist_ok=True)
        logging.info(f"Monitoring '{self.needs_action_dir}' for new files.")
        logging.info(f"Gemini plans will be saved to '{self.plans_dir}'.")

    def on_created(self, event):
        if event.is_directory:
            return

        file_path = Path(event.src_path)
        if file_path.parent != self.needs_action_dir:
            return # Only process files directly in Needs_Action

        logging.info(f"New file detected: {file_path.name}")
        self.process_new_file(file_path)

    def process_new_file(self, file_path):
        try:
            # 1. Read file content
            with open(file_path, 'r', encoding='utf-8') as f:
                file_content = f.read()

            logging.info(f"Sending content of '{file_path.name}' to Gemini...")

            # 2. Call Gemini CLI programmatically
            # The prompt asks for a summary and a structured plan in Markdown.
            gemini_prompt = (
                "Summarize this task and create a structured execution plan in Markdown format. "
                "The plan should include an 'Objective' and detailed 'Steps'. "
                "Here is the task content:

"
                f"{file_content}"
            )
            
            # Use subprocess to call the 'gemini' CLI
            # Assuming 'gemini' CLI is in your system's PATH
            # Using --model=gemini-1.5-flash for faster responses, can be changed to gemini-1.5-pro
            command = [
                "gemini", "ask",
                "--model=gemini-1.5-flash", # Or gemini-1.5-pro for more complex tasks
                gemini_prompt
            ]
            
            # Execute the command
            result = subprocess.run(
                command,
                capture_output=True,
                text=True, # Capture output as text
                check=False, # Do not raise an exception for non-zero exit codes immediately
                encoding='utf-8'
            )

            if result.returncode == 0:
                gemini_output = result.stdout.strip()
                logging.info(f"Gemini response received for '{file_path.name}'.")

                # 3. Save Gemini output into Plans folder
                original_filename_stem = file_path.stem # filename without extension
                plan_filename = f"Gemini_Plan_{original_filename_stem}.md"
                plan_filepath = self.plans_dir / plan_filename

                with open(plan_filepath, 'w', encoding='utf-8') as f:
                    # Add a simple header to the generated plan
                    timestamp = datetime.datetime.now().isoformat()
                    f.write(f"--- created: {timestamp} ---

")
                    f.write(gemini_output)
                logging.info(f"Gemini plan saved to '{plan_filepath}'.")
            else:
                logging.error(f"Gemini CLI call failed for '{file_path.name}'.")
                logging.error(f"Exit Code: {result.returncode}")
                logging.error(f"Stderr: {result.stderr.strip()}")
                logging.error(f"Stdout: {result.stdout.strip()}") # May contain error messages from Gemini itself

        except FileNotFoundError:
            logging.error(f"Error: 'gemini' command not found. Please ensure Gemini CLI is installed and in your system's PATH.")
        except Exception as e:
            logging.error(f"An unexpected error occurred while processing '{file_path.name}': {e}")

def run_gemini_orchestrator(base_vault_path='AI_Employee_Vault'):
    path_to_monitor = Path(base_vault_path) / 'Needs_Action'
    event_handler = GeminiOrchestratorHandler(base_vault_path)
    observer = Observer()
    observer.schedule(event_handler, str(path_to_monitor), recursive=False)

    logging.info(f"Starting Gemini Orchestrator. Monitoring '{path_to_monitor}'...")
    observer.start()
    try:
        while True:
            time.sleep(1) # Keep the observer running
    except KeyboardInterrupt:
        observer.stop()
        logging.info("Gemini Orchestrator stopped by user.")
    except Exception as e:
        logging.error(f"Gemini Orchestrator encountered an error: {e}")
    finally:
        observer.join() # Wait until the observer thread terminates

if __name__ == "__main__":
    # Note: Ensure you have the Google Gemini CLI installed and configured.
    # You can typically install it via: pip install google-generativeai
    # And then configure with: gemini configure
    run_gemini_orchestrator()