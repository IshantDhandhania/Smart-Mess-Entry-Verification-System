# Smart Mess Entry & Verification System 🍽️

A Python-based console application designed to simplify and manage student entry verification in a university mess using time-limited tokens, payment checks, and floor capacity management.

## 📌 About the Project

The Smart Mess Entry & Verification System is a mini-project developed as part of the Computational Thinking and Programming course at Bennett University.

The system provides a structured way to verify mess entry for hostellers and day scholars while maintaining entry records and managing dining-floor occupancy.

## ✨ Features

- Student registration for hostellers and day scholars.
- Random token generation for registered students.
- Tokens valid for 60 seconds.
- Prevention of duplicate token usage.
- Payment confirmation for day scholars.
- Ground and First floor entry management.
- Floor capacity restrictions.
- Entry logging using CSV files.
- Session report generation.

## 🛠️ Technologies Used

- Python 3
- JSON for student data storage
- CSV for entry logging
- Python Standard Library:
  - `secrets`
  - `datetime`
  - `csv`
  - `json`
  - `pathlib`

## 🚀 How to Run

**Step 1:** Install Python 3.

**Step 2:** Clone this repository:

```bash
git clone YOUR_REPOSITORY_URL
```

**Step 3:** Open the project folder:

```bash
cd Smart-Mess-Entry-Verification-System
```

**Step 4:** Run the application:

```bash
python smart_mess_system.py
```

## 🧪 Testing

The project report documents 10 executed test cases, covering scenarios such as:

- Successful student entry.
- Duplicate token rejection.
- Expired token rejection.
- Invalid token rejection.
- Unconfirmed day-scholar payment.
- Floor capacity restrictions.
- Duplicate student registration.
- Report generation.

## 🎯 Learning Outcomes

Through this project, we explored:

- Python functions and modular programming.
- Lists, dictionaries and sets.
- Conditional statements and loops.
- JSON and CSV file handling.
- Exception handling.
- Problem decomposition and algorithm design.
- Decision trees and flowcharts.

## 🔮 Future Improvements

- Graphical user interface using Tkinter or web technologies.
- QR-code generation and scanning.
- SQLite database integration.
- Exit verification.
- Administrator login.
- Persistent meal-wise occupancy.
- Graphical reports.

## 👨‍💻 Contributors

This project was collaboratively developed by:

• Ishant Dhandhania 
• Krish Kumar
• Ishan Khan

**Developed as part of the B.Tech CSE curriculum at Bennett University.**
