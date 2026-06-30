import json
import csv
import os
import logging
import re

INPUT_FILE = "reports/users.json"
OUTPUT_FILE = "reports/validation_report.csv"

os.makedirs("reports", exist_ok=True)
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/application.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def is_valid_email(email):
    return re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email) is not None

def validate_users():
    logging.info("Starting user data validation.")

    with open(INPUT_FILE, "r") as file:
        data = json.load(file)

    users = data["users"]
    issues = []

    for user in users:
        user_id = user.get("id")
        first_name = user.get("firstName")
        last_name = user.get("lastName")
        email = user.get("email")

        if not first_name:
            issues.append([user_id, "Missing first name"])

        if not last_name:
            issues.append([user_id, "Missing last name"])

        if not email:
            issues.append([user_id, "Missing email"])
        elif not is_valid_email(email):
            issues.append([user_id, "Invalid email format"])

    with open(OUTPUT_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["user_id", "issue"])

        if issues:
            writer.writerows(issues)
        else:
            writer.writerow(["None", "No validation issues found"])

    logging.info(f"Validation complete. Issues found: {len(issues)}")
    print("Validation complete.")
    print(f"Issues found: {len(issues)}")
    print(f"Report created: {OUTPUT_FILE}")

if __name__ == "__main__":
    validate_users()