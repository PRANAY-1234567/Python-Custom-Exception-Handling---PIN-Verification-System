# Python Custom Exception Handling - PIN Verification System

## 📌 Overview

This project demonstrates the creation and use of a **custom exception** in Python. The program simulates a simple PIN verification system where a user gets a maximum of three attempts to enter the correct PIN.

If the user fails all three attempts, a custom `SecurityException` is raised, preventing unauthorized access.

This project is useful for understanding custom exceptions, user authentication logic, and exception handling in Python.

---

## 🚀 Features

* User PIN authentication
* Maximum 3 login attempts
* Custom exception implementation
* Access control mechanism
* Beginner-friendly code structure
* Demonstrates secure input validation concepts

---

## 🛠️ Technologies Used

* Python 3

---

## 📂 Project Structure

```text
├── pin_verification.py
├── README.md
```

---

## 💻 Source Code

```python
class SecurityException(Exception):
    pass


try:
    count = 0

    while count < 3:
        pin = int(input("Enter PIN : "))

        if pin != 1234:
            count += 1
        else:
            break

    if count == 3:
        raise SecurityException("Invalid PIN")

    print("Welcome")

except SecurityException as e:
    print("Error :", e)
```

---

## ▶️ How to Run

### Clone the Repository

```bash
git clone https://github.com/your-username/python-pin-verification.git
cd python-pin-verification
```

### Run the Program

```bash
python pin_verification.py
```

---

## 📋 Sample Outputs

### Successful Login

```text
Enter PIN : 1111
Enter PIN : 2222
Enter PIN : 1234
Welcome
```

### Failed Login

```text
Enter PIN : 1111
Enter PIN : 2222
Enter PIN : 3333
Error : Invalid PIN
```

---

## 🧠 Concepts Covered

* Custom Exceptions
* Inheritance from Exception Class
* Exception Handling
* User Authentication Logic
* Input Validation
* Control Flow using Loops

---

## 🔍 How It Works

### Step 1: Create Custom Exception

```python
class SecurityException(Exception):
    pass
```

The custom exception inherits from Python's built-in `Exception` class.

---

### Step 2: Validate User PIN

The program allows up to three attempts:

```python
while count < 3:
```

---

### Step 3: Raise Exception

If all attempts fail:

```python
raise SecurityException("Invalid PIN")
```

A custom exception object is created and thrown.

---

### Step 4: Handle Exception

```python
except SecurityException as e:
```

The exception is caught and displayed to the user.

---

## 🎯 Learning Objectives

By completing this project, you will learn:

* How to create custom exceptions
* When to use custom exceptions
* How `raise` works in Python
* How authentication systems handle invalid credentials
* Best practices for exception-based error handling

---

## 🔐 Real-World Applications

This concept is commonly used in:

* ATM PIN validation systems
* Banking applications
* Login authentication systems
* Access control software
* Security monitoring applications

---

## 🔮 Future Improvements

* Mask PIN input using the `getpass` module
* Store PIN securely in a database
* Lock account after failed attempts
* Add OTP verification
* Implement user registration and login system
* Create a GUI version using Tkinter

---

## 👨‍💻 Author

**Pranay Jadhao**

Electronics & Telecommunication Engineer

Aspiring Software & Embedded Systems Engineer

LinkedIn: [www.linkedin.com/in/pranayjadhao](http://www.linkedin.com/in/pranayjadhao)

GitHub: https://github.com/

---

## 📄 License

This project is open-source and available for educational and learning purposes.

<img width="553" height="877" alt="image" src="https://github.com/user-attachments/assets/7f96e812-6c1b-48db-97e4-8ba505985e70" />


<img width="722" height="858" alt="image" src="https://github.com/user-attachments/assets/be3bd4d7-69b9-4cb6-9e35-947efe4e2ccb" />
