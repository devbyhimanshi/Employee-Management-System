# Employee Management System (Python - File Based)

A simple console-based Employee Management System built using Python.
The system supports Admin and Employee login, employee record management, and salary slip generation using local files for storage.

## 📌 Features

### 👨‍💼 Admin Panel

* Secure admin login
* Auto-generated Employee IDs
* Add new employees with department, city, salary, and password
* View all employees sorted by salary (highest first)
* Department-wise salary summary
* Total salary calculation

### 👩‍💻 Employee Panel

* Employee login using ID & password
* View detailed salary slip including:

  * Basic Salary
  * DA (12%)
  * HRA (20%)
  * Gross Salary



##  Files Used for Storage

| File Name      | Purpose                               |
| -------------- | ------------------------------------- |
| `admin.txt`    | Stores admin username & password      |
| `employee.xls` | Stores employee records               |
| `login.xls`    | Stores employee login credentials     |
| `autoID.xls`   | Keeps track of last used Employee IDs |

> Note: These are tab-separated text files (not actual Excel format).

## 🔐 Default Admin Credentials

Username: `admin`
Password: `admin123`

(Automatically created when the program runs for the first time.)

## ▶ How to Run

1. Install Python (3.x recommended)
2. Save the code as:
main.py

4. Run:
```bash
python main.py

## 💻 System Requirements

* Windows OS (uses `msvcrt` for key input)
* Python 3.x

## ⚠ Limitations

* Works only on Windows due to `msvcrt`
* File-based storage only
* No password encryption
* Console interface only


## 🚀 Future Improvements (Optional)

* GUI version
* Cross-platform compatibility

---

## 👩‍🎓 Purpose

Developed as a beginner-friendly learning project to practice:

* File handling
* Authentication system
* Menu-driven console programs
* Salary calculation logic

### 👨‍💻 Author

**Himanshi Jain**
BCA Student — Dezyne Ecole College
