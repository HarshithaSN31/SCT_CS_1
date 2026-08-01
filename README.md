# Caesar Cipher Encryption & Decryption Tool

## 📌 Project Overview

This project is a Python-based Caesar Cipher Encryption and Decryption tool developed as part of the **SkillCraft Technology Cyber Security Internship (Task 01)**.

The program allows users to encrypt and decrypt text by shifting alphabetic characters using a user-defined shift value. It demonstrates the fundamentals of classical cryptography, string manipulation, and secure text transformation techniques.

---

## 🚀 Features

- Encrypt text using the Caesar Cipher algorithm
- Decrypt encrypted messages
- User-defined shift value
- Supports uppercase and lowercase letters
- Preserves spaces, numbers, and special characters
- Simple command-line interface

---

## 🛠️ Technologies Used

- Python 3

---

## 📂 Project Structure

```
SCT_CS_1/
│
├── caesar_cipher.py
└── README.md
```

---

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/HarshithaSN31/SCT_CS_1.git
```

2. Navigate to the project folder:

```bash
cd SCT_CS_1
```

3. Run the program:

```bash
python caesar_cipher.py
```

---

## 💻 Example

### Encryption

**Input**

```
Enter your choice: encrypt
Enter your message: Hello World
Enter the shift value: 3
```

**Output**

```
Result: Khoor Zruog
```

---

### Decryption

**Input**

```
Enter your choice: decrypt
Enter your message: Khoor Zruog
Enter the shift value: 3
```

**Output**

```
Result: Hello World
```

---

## 📖 How It Works

The Caesar Cipher is a substitution encryption technique where each letter in the message is shifted by a fixed number of positions in the alphabet.

For example, with a shift value of 3:

```
A → D
B → E
C → F
...
X → A
Y → B
Z → C
```

The program uses character conversion and modular arithmetic to ensure letters wrap correctly within the alphabet.

---

## 🎯 Learning Outcomes

Through this project, I learned:

- Basics of cryptography and encryption techniques
- Implementation of the Caesar Cipher algorithm
- Python loops and conditional statements
- String manipulation
- Character encoding using `ord()` and `chr()`
- Handling user input and output

---

## 📜 Internship Details

**Organization:** SkillCraft Technology  
**Track:** Cyber Security  
**Task:** Task 01 - Caesar Cipher Encryption & Decryption Tool

---

## 👩‍💻 Author

**Harshitha SN**

GitHub: https://github.com/HarshithaSN31

---

## 📄 License

This project is created for educational and internship purposes.