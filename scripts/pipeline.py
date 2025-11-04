import os
import subprocess
from datetime import datetime

LOG_FILE = "logs/pipeline_log.txt"

def log(message):
    with open(LOG_FILE, "a") as logf:
        logf.write(f"{datetime.now()} | {message}\n")

def run_stage(stage_name, command):
    log(f"START {stage_name}")
    print(f"\n🚀 Running {stage_name}...")
    result = subprocess.run(command, shell=True)
    if result.returncode == 0:
        log(f"SUCCESS {stage_name}")
        print(f"✅ {stage_name} completed.")
    else:
        log(f"FAILURE {stage_name}")
        print(f"❌ {stage_name} failed.")

def main():
    os.makedirs("logs", exist_ok=True)

    stages = [
        ("Extraction", "python scripts/extract.py"),
        ("Transformation", "python scripts/transform.py"),
        ("Loading", "python scripts/load.py"),
        ("Delivery", "python scripts/deliver.py"),
    ]

    for name, cmd in stages:
        run_stage(name, cmd)

    log("PIPELINE RUN COMPLETED")

if __name__ == "__main__":
    main()
