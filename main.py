import subprocess
import sys
import time

print("=" * 60)
print("Enterprise Workflow Orchestration Platform")
print("=" * 60)

steps = [
    ("Retrieve API Data", [sys.executable, "api/get_users.py"]),
    ("Validate User Data", [sys.executable, "scripts/validate_users.py"]),
    ("Load Database", [sys.executable, "database/load_users.py"]),
    ("Archive Reports", ["powershell", "-ExecutionPolicy", "Bypass", "-File", "scripts/archive_reports.ps1"])
]

for name, command in steps:
    print(f"\nStarting: {name}")

    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    if result.stdout:
        print(result.stdout)

    if result.returncode != 0:
        print(f"{name} failed.")
        print(result.stderr)
        print("Workflow stopped.")
        sys.exit(1)

    print(f"{name} completed successfully.")
    time.sleep(1)

print("\nWorkflow completed successfully.")