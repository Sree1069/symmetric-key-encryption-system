# 🔐 Symmetric Key Encryption System

A web-based cryptography application developed using **Django** that demonstrates the working of various **Symmetric Key Encryption Algorithms**. Users can encrypt and decrypt text using a common secret key while learning about different encryption techniques.

---

## 📌 Project Overview

This project provides an interactive platform for understanding and experimenting with symmetric key cryptography. It supports multiple encryption algorithms and displays their working principles, security levels, and comparisons.

---

## 🚀 Features

* Encrypt plain text using a secret key.
* Decrypt encrypted text using the same key.
* Support for multiple symmetric encryption algorithms.
* User-friendly web interface.
* Algorithm information and comparison section.
* Visual representation of encryption and decryption workflow.
* Educational cryptography dashboard.

---

## 🔑 Supported Algorithms

| Algorithm  | Description                                |
| ---------- | ------------------------------------------ |
| AES        | Advanced Encryption Standard               |
| DES        | Data Encryption Standard                   |
| Triple DES | Enhanced version of DES                    |
| Blowfish   | Fast block cipher with variable key length |
| Twofish    | Advanced symmetric block cipher            |
| RC6        | AES finalist algorithm                     |
| Serpent    | Highly secure AES finalist                 |
| MARS       | IBM-developed AES candidate                |

---

## ⚙️ Working Process

### Encryption

1. User enters plaintext.
2. User enters a secret key.
3. User selects an encryption algorithm.
4. System encrypts the text.
5. Ciphertext is displayed.

### Decryption

1. User enters encrypted text.
2. User enters the same secret key.
3. User selects the same algorithm.
4. System decrypts the ciphertext.
5. Original plaintext is displayed.

---

## 🛠️ Technologies Used

* Python 3.x
* Django
* HTML5
* CSS3
* JavaScript
* PyCryptodome

---

## 📂 Project Structure

```
crypto_project/
│
├── crypto_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── encryption_app/
│   ├── algorithms/
│   │   ├── aes.py
│   │   ├── des.py
│   │   ├── tdes.py
│   │   ├── blowfish.py
│   │   ├── twofish.py
│   │   ├── rc6.py
│   │   ├── serpent.py
│   │   └── mars.py
│   │
│   ├── templates/
│   │   ├── index.html
│   │   └── home.html
│   │
│   ├── static/
│   │   └── images/
│   │
│   ├── views.py
│   └── urls.py
│
├── db.sqlite3
├── manage.py
└── README.md
```

---

## 📥 Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/symmetric-key-encryption-system.git
cd symmetric-key-encryption-system
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux/Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install django
pip install pycryptodome
```

### Run Server

```bash
python manage.py runserver
```

Open browser:

```text
http://127.0.0.1:8000/
```

---

## 📊 Algorithm Comparison

| Algorithm  | Security  | Speed     | Key Size        |
| ---------- | --------- | --------- | --------------- |
| AES        | Very High | Fast      | 128/192/256-bit |
| DES        | Low       | Fast      | 56-bit          |
| Triple DES | Medium    | Slow      | 168-bit         |
| Blowfish   | High      | Fast      | 32-448 bit      |
| Twofish    | High      | Fast      | 128/192/256-bit |
| RC6        | High      | Very Fast | 128/192/256-bit |
| Serpent    | Very High | Medium    | 128/192/256-bit |
| MARS       | High      | Medium    | 128-448 bit     |

---

## 🎯 Learning Objectives

* Understand symmetric key cryptography.
* Learn encryption and decryption processes.
* Compare different encryption algorithms.
* Explore practical cryptography implementation using Python and Django.

---

## 👨‍💻 Developed By

**Sree Latha**

Department of Computer Science & Engineering

Yogi Vemana University

---

## 📜 License

This project is developed for educational and academic purposes.
