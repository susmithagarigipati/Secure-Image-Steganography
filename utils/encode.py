import cv2

def encode_image(image_path, data, output_path):
    img = cv2.imread(image_path)

    if img is None:
        print("❌ Error: Image not found")
        return

    data += "#####"
    binary_data = ''.join(format(ord(i), '08b') for i in data)

    data_index = 0

    for row in img:
        for pixel in row:
            for n in range(3):  # RGB channels
                if data_index < len(binary_data):
                    pixel[n] = int(format(pixel[n], '08b')[:-1] + binary_data[data_index], 2)
                    data_index += 1

    cv2.imwrite(output_path, img)
    print("✅ Data encoded successfully into image!")