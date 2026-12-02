"""
Smart Mess Entry & Verification System
Computational Thinking and Programming | Bennett University
Milestone 2 implementation
"""

import csv
import json
import secrets
import string
from datetime import datetime
from pathlib import Path

DATA_DIR = Path("data")
STUDENT_FILE = DATA_DIR / "students.json"
LOG_FILE = DATA_DIR / "entry_log.csv"
REPORT_FILE = Path("report.txt")

TOKEN_VALIDITY_SECONDS = 60
GROUND_LIMIT = 800
FIRST_LIMIT = 700
MEALS = {"breakfast", "lunch", "dinner"}

students = {}
tokens = {}
entry_log = []
occupancy = {"Ground": 0, "First": 0}


def setup_files():
    """Create the data folder and required CSV file if they do not exist."""
    DATA_DIR.mkdir(exist_ok=True)
    if not LOG_FILE.exists():
        with LOG_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["timestamp", "student_id", "meal", "floor", "status", "reason"])


def load_students():
    """Load registered students from JSON storage."""
    global students
    if STUDENT_FILE.exists():
        try:
            with STUDENT_FILE.open("r", encoding="utf-8") as file:
                students = json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Warning: student data could not be read. Starting with an empty list.")
            students = {}


def save_students():
    """Save the student dictionary to a JSON file."""
    with STUDENT_FILE.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)


def record_event(student_id, meal, floor, status, reason=""):
    """Add an event to memory and append it to the CSV log."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    row = {
        "timestamp": timestamp,
        "student_id": student_id,
        "meal": meal,
        "floor": floor,
        "status": status,
        "reason": reason
    }
    entry_log.append(row)

    with LOG_FILE.open("a", newline="", encoding="utf-8") as file:
        csv.writer(file).writerow(
            [timestamp, student_id, meal, floor, status, reason]
        )


def register_student():
    """Register a hosteller or day scholar."""
    print("\n--- Student Registration ---")
    student_id = input("Student ID: ").strip().upper()
    if not student_id:
        print("Student ID cannot be empty.")
        return
    if student_id in students:
        print("This student ID is already registered.")
        return

    name = input("Student name: ").strip()
    student_type = input("Type (hosteller/day_scholar): ").strip().lower()
    floor = input("Access floor (Ground/First/Both): ").strip().title()

    if not name:
        print("Name cannot be empty.")
    elif student_type not in {"hosteller", "day_scholar"}:
        print("Invalid student type.")
    elif floor not in {"Ground", "First", "Both"}:
        print("Invalid floor selection.")
    else:
        students[student_id] = {
            "name": name,
            "type": student_type,
            "floor": floor
        }
        save_students()
        print("Student registered successfully.")


def generate_token():
    """Create a random, time-limited token for a registered student."""
    print("\n--- Token Generation ---")
    student_id = input("Student ID: ").strip().upper()
    if student_id not in students:
        print("Student not found. Register the student first.")
        return

    meal = input("Meal (breakfast/lunch/dinner): ").strip().lower()
    if meal not in MEALS:
        print("Invalid meal.")
        return

    if students[student_id]["type"] == "day_scholar":
        payment = input("Has payment been confirmed? (yes/no): ").strip().lower()
        if payment != "yes":
            print("Payment not confirmed. Token not generated.")
            return

    alphabet = string.ascii_uppercase + string.digits
    token = "TKN" + "".join(secrets.choice(alphabet) for _ in range(8))
    tokens[token] = {
        "student_id": student_id,
        "meal": meal,
        "created_at": datetime.now(),
        "used": False
    }
    print("Token generated:", token)
    print("Validity: 60 seconds; one successful use only.")


def choose_floor(student):
    """Select an allowed floor while respecting the floor capacity."""
    access = student["floor"]
    if access == "Both":
        if occupancy["Ground"] < GROUND_LIMIT:
            access = "Ground"
        else:
            access = "First"

    if access == "Ground" and occupancy["Ground"] >= GROUND_LIMIT:
        return None
    if access == "First" and occupancy["First"] >= FIRST_LIMIT:
        return None
    return access


def verify_entry():
    """Validate token, expiry, duplicate use and floor capacity."""
    print("\n--- Entry Verification ---")
    token = input("Enter token: ").strip().upper()
    data = tokens.get(token)

    if data is None:
        print("Rejected: invalid token.")
        record_event("N/A", "N/A", "N/A", "REJECTED", "Invalid token")
        return

    student_id = data["student_id"]
    meal = data["meal"]

    if data["used"]:
        print("Rejected: token already used.")
        record_event(student_id, meal, "N/A", "REJECTED", "Duplicate token")
        return

    age = (datetime.now() - data["created_at"]).total_seconds()
    if age > TOKEN_VALIDITY_SECONDS:
        print("Rejected: token expired.")
        record_event(student_id, meal, "N/A", "REJECTED", "Expired token")
        return

    floor = choose_floor(students[student_id])
    if floor is None:
        print("Rejected: assigned floor is full.")
        record_event(student_id, meal, "N/A", "REJECTED", "Floor capacity reached")
        return

    data["used"] = True
    occupancy[floor] += 1
    record_event(student_id, meal, floor, "ALLOWED", "Verified")
    print("ENTRY ALLOWED")
    print("Student:", students[student_id]["name"])
    print("Meal:", meal.title())
    print("Assigned floor:", floor)


def show_occupancy():
    """Display current admitted counts against floor limits."""
    print("\n--- Current Occupancy ---")
    print(f"Ground: {occupancy['Ground']} / {GROUND_LIMIT}")
    print(f"First : {occupancy['First']} / {FIRST_LIMIT}")
    print("Note: counts are for this running session.")


def generate_report():
    """Summarize the current session and save the summary to report.txt."""
    total = len(entry_log)
    allowed = sum(row["status"] == "ALLOWED" for row in entry_log)
    rejected = total - allowed
    lines = [
        "SMART MESS ENTRY & VERIFICATION SYSTEM",
        "Session Report",
        f"Generated: {datetime.now():%Y-%m-%d %H:%M:%S}",
        f"Total attempts: {total}",
        f"Allowed entries: {allowed}",
        f"Rejected entries: {rejected}",
        f"Ground occupancy: {occupancy['Ground']}/{GROUND_LIMIT}",
        f"First occupancy: {occupancy['First']}/{FIRST_LIMIT}",
    ]
    REPORT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n" + "\n".join(lines))
    print("Report saved to report.txt")


def show_menu():
    print("\n========== SMART MESS SYSTEM ==========")
    print("1. Register student")
    print("2. Generate token")
    print("3. Verify entry")
    print("4. Show occupancy")
    print("5. Generate report")
    print("6. Exit")


def main():
    setup_files()
    load_students()
    print("Smart Mess Entry & Verification System")
    while True:
        show_menu()
        choice = input("Choose an option (1-6): ").strip()
        if choice == "1":
            register_student()
        elif choice == "2":
            generate_token()
        elif choice == "3":
            verify_entry()
        elif choice == "4":
            show_occupancy()
        elif choice == "5":
            generate_report()
        elif choice == "6":
            print("System closed.")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 6.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram stopped safely.")
