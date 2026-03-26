import cv2

def decode_image(image_path):
    img = cv2.imread(image_path)

    if img is None:
        print("❌ Error: Image not found")
        return ""

    binary_data = ""

    # Extract LSB from each pixel
    for row in img:
        for pixel in row:
            for n in range(3):  # RGB channels
                binary_data += format(pixel[n], '08b')[-1]

    # Split into bytes (8 bits)
    all_bytes = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]

    decoded_data = ""

    # Convert bytes to characters
    for byte in all_bytes:
        decoded_data += chr(int(byte, 2))
        if decoded_data.endswith("#####"):
            break

    return decoded_data[:-5]