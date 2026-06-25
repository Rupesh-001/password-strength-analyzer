# 🔐 Password Strength Analyzer

A web-based Password Strength Analyzer developed using Flask, HTML, CSS, and JavaScript. The application evaluates password security based on length, complexity, and uniqueness, provides suggestions for improvement, and includes modern UI features such as a live strength meter, dark mode, and automatic password generation.

## 🌐 Live Demo
👉 https://password-strength-analyzer-ptxu.onrender.com

## ✨ Features

* ✅ Password Length Validation
* ✅ Complexity Check (Uppercase, Lowercase, Numbers, Special Characters)
* ✅ Password Strength Rating (Weak, Medium, Strong)
* ✅ Suggestions to Improve Weak Passwords
* ✅ Detection of Common Passwords
* ✅ Prevention of Password Reuse using SHA-256 Hashed Password Storage
* ✅ Show/Hide Password Functionality
* ✅ Auto-Generate Strong Password
* ✅ Live Password Strength Meter
* ✅ Copy Password to Clipboard
* ✅ Dark Mode
* ✅ Mobile Responsive Design

## 🛠️ Technologies Used

* Frontend: HTML5, CSS3, JavaScript
* Backend: Python, Flask
* Security: SHA-256 Hashing
* Storage: Local Text File (`passwords.txt`)
* Version Control: Git & GitHub

## 📂 Project Structure

```text
password-strength-analyzer/
│
├── app.py
├── requirements.txt
├── passwords.txt
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## 🚀 Installation

1. Clone the repository:

```bash
git clone https://github.com/Rupesh-001/password-strength-analyzer.git
cd password-strength-analyzer
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
python app.py
```

4. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 🔒 Security Implementation

* Passwords are evaluated based on multiple security parameters.
* Previously used passwords are stored as SHA-256 hashes instead of plain text.
* Common passwords are detected and flagged as insecure.
* Suggestions are provided to help users create stronger passwords.

## 🌐 Deployment

This project can be deployed on platforms such as Render using:

Build Command:

```text
pip install -r requirements.txt
```

Start Command:

```text
gunicorn app:app
```

## 📸 Screenshots
<img width="1917" height="860" alt="image" src="https://github.com/user-attachments/assets/230f9c13-b6bf-4ae3-be97-5bb4d5406859" />
<img width="1911" height="845" alt="image" src="https://github.com/user-attachments/assets/af1384a6-8381-4e8c-b5d7-66ce21fda8e4" />

Generated Passwords
<img width="1907" height="858" alt="image" src="https://github.com/user-attachments/assets/f4f30071-1eff-455e-9159-d570b35c5cb4" />

Check Password Strength
<img width="1918" height="842" alt="image" src="https://github.com/user-attachments/assets/bbcb98e3-80d0-4f20-b649-23d8481e18ca" />






