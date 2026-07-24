# 🔐 Username & PIN-Code Validator

A Python command-line utility that prompts users to input a username and a PIN code, verifying both against custom validation criteria before granting approval.

---

## 📋 Validation Rules

### 👤 Username Rules
* Must be between **6 and 12 characters** long.
* Must contain **alphabetic characters only** (`a-z`, `A-Z`).
* Must **not** contain spaces or numbers.

### 🔢 PIN-Code Rules
* Must contain **numeric digits only**.
* Must be between **4 and 6 digits** in length.
* Must **not** consist of recurring identical digits (e.g., `1111`, `999999`).

---

## 🚀 How to Run

### Prerequisites
* Python 3.x installed on your system.

### Running the Script

1. Open your terminal or command prompt.
2. Run the script:
   ```bash
   python main.py

   
## Validator be like:
Enter a username: qwerty
Your username has been verified as 'qwerty'!
Enter a PIN-Code: 123123
Your PIN-Code has been verified as 123123!

Congratulations!
Your username is 'qwerty'
Your PIN-Code is '123123'
