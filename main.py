from utils.encode import encode_image
from utils.decode import decode_image
from utils.encryption import encrypt_message, decrypt_message

import logging

# Logging setup
logging.basicConfig(filename="logs/app.log", level=logging.INFO)

while True:
    print("\n===== Secure Image Steganography =====")
    print("1. Hide Message")
    print("2. Extract Message")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        image_path = input("Enter input image path: ")
        message = input("Enter secret message: ")
        output_path = input("Enter output image path: ")

        try:
            # Encrypt message
            encrypted_msg = encrypt_message(message).decode()

            # Encode into image
            encode_image(image_path, encrypted_msg, output_path)

            logging.info("Message encoded successfully")
            print("✅ Secure message hidden successfully!")

        except Exception as e:
            print("❌ Error:", e)

    elif choice == "2":
        image_path = input("Enter image path: ")

        try:
            # Decode from image
            extracted_data = decode_image(image_path)

            # Decrypt message
            decrypted_msg = decrypt_message(extracted_data.encode())

            logging.info("Message decoded successfully")
            print("🔓 Hidden Message:", decrypted_msg)

        except Exception as e:
            print("❌ Error:", e)

    elif choice == "3":
        print("Exiting program...")
        break

    else:
        print("❌ Invalid choice")