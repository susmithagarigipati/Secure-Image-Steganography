# 🔐 Secure Image Steganography System

## 📌 Project Description
This project is a secure image steganography system that hides sensitive data inside images using the Least Significant Bit (LSB) technique. To enhance security, the hidden data is encrypted before embedding and decrypted after extraction.

## 🚀 Features
- Hide secret messages inside images
- Extract hidden messages from images
- Encryption using Fernet (Cryptography library)
- LSB-based image steganography
- Error handling and logging system
- Modular code structure

## 🛠️ Technologies Used
- Python
- OpenCV
- Cryptography (Fernet)

## 📂 Project Structure
Image_Steganography_Project/
│
├── main.py
├── README.md
│
├── utils/
│   ├── encode.py
│   ├── decode.py
│   ├── encryption.py
│
├── logs/
├── assets/

## ▶️ How to Run
1. Install dependencies:
   pip install opencv-python cryptography

2. Run program:
   python main.py

## 🔐 Security
- Data is encrypted before embedding
- Ensures confidentiality and protection

## 📌 Future Enhancements
- GUI interface
- File hiding support
- Password-based encryption

## 👩‍💻 Author
Susmitha