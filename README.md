# PRODIGY_CS_02
Developed a simple image encryption tool using pixel manipulation. where you can perform operations like swapping pixel values or applying a basic mathematical operation to each pixel. Allow users to encrypt and decrypt images.

## Pixel Manipulation for Image Encryption

A Python application that encrypts and decrypts images using pixel manipulation (XOR operation) through a user-friendly Tkinter interface. Perfect for learning basic image processing and encryption concepts. It also allows users to swap the RGB values of pixels in an image.

### Features
1. Load any .png, .jpg, .jpeg, or .bmp image.
2. Apply encryption using XOR on RGB pixel values.
3. Decrypt the image using the same key.
4. GUI built using Tkinter — no command-line interaction required.
5. Save the encrypted or decrypted image easily.

### How It Works
This tool uses a basic symmetric encryption method:
- Each RGB pixel is XOR-ed with a numeric key (0–255).
- To decrypt, the same XOR operation is repeated with the same key (since XOR is reversible).

### Requirements
- Python 3.x
- Python Imaging Library (Pillow)

### Usage
1. Clone or download this repository.
2. Run the Python file: `image_encryptor.py`

### How to Use
1. Click "Load Image" and choose an image file.
2. Enter an encryption/decryption key (any number between 0 and 255).
3. Click "Encrypt" to obfuscate the image.
4. Click "Decrypt" to restore the image (using the same key).
5. Choose the location to save the output image.

**Note**: You must remember the key you used — without it, you can't decrypt the image.


