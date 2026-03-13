# Blockchain-Based E-Voting System

A secure and transparent voting system built using blockchain technology.  
This project ensures vote integrity, prevents tampering, and allows transparent vote tracking.

## 🚀 Features

- Secure vote casting
- Blockchain-based vote storage
- Tamper-proof vote records
- Blockchain explorer UI
- Anonymous voter verification using hashing

## 🛠 Tech Stack

Backend:
- Python
- Django

Frontend:
- HTML
- Bootstrap

Blockchain Logic:
- Custom Python Blockchain implementation
- SHA256 hashing

Database:
- SQLite

## 📊 System Architecture

Voter → Vote Submission → Hashing → Blockchain Block → Stored in Chain

Each block contains:
- Block index
- Timestamp
- Votes
- Previous block hash
- Current block hash

## 🔍 Blockchain Explorer

Users can view the full blockchain through:
http://127.0.0.1:8000/explorer/

It shows:

- Block number
- Timestamp
- Votes
- Current hash
- Previous hash

## ⚙️ Installation

Clone the repository:
git clone https://github.com/Chethan988/evoting-blockchain.git


It shows:

- Block number
- Timestamp
- Votes
- Current hash
- Previous hash

## ⚙️ Installation

Clone the repository:


git clone https://github.com/Chethan988/evoting-blockchain.git


Navigate to project:


cd evoting-blockchain


Create virtual environment:


python -m venv venv


Activate environment:

Windows


venv\Scripts\activate


Install dependencies:


pip install -r requirements.txt


Run migrations:


python manage.py migrate


Start server:


python manage.py runserver


## 📷 Project Demo

Example Blockchain Output:

Block 1 → Genesis Block  
Block 2 → Contains hashed votes

Votes are stored as SHA256 hashes to maintain voter anonymity.

## 👨‍💻 Author
Chethan

Final Year Project  
Blockchain-Based E-Voting System
4️⃣ Scroll down and click
Commit new file

## 🧩 System Architecture

```mermaid
flowchart LR
A[Voter] --> B[Vote Form - Django]
B --> C[Hash Vote]
C --> D[Add Vote to Block]
D --> E[Generate Block Hash]
E --> F[Append to Blockchain]
F --> G[Blockchain Explorer UI]


