import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os

def xor_pixel(pixel, key):
    r, g, b = pixel
    return (r ^ key, g ^ key, b ^ key)

def process_image(mode):
    try:
        key = int(key_entry.get())
        if not (0 <= key <= 255):
            raise ValueError("Key must be between 0 and 255.")
    except:
        messagebox.showerror("Invalid Key", "Please enter a valid key (0-255).")
        return

    if not image_path:
        messagebox.showerror("No Image", "Please load an image first.")
        return

    img = Image.open(image_path)
    pixels = img.load()

    for i in range(img.width):
        for j in range(img.height):
            pixels[i, j] = xor_pixel(pixels[i, j], key)

    save_path = filedialog.asksaveasfilename(defaultextension=".png",
                                             filetypes=[("PNG files", "*.png"), ("All files", "*.*")],
                                             title=f"Save {mode}ed image")
    if save_path:
        img.save(save_path)
        messagebox.showinfo("Success", f"Image {mode}ed and saved to:\n{save_path}")

def load_image():
    global image_path, img_display
    file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp")])
    if file_path:
        image_path = file_path
        img = Image.open(file_path)
        img.thumbnail((200, 200))
        img_tk = ImageTk.PhotoImage(img)
        img_display.configure(image=img_tk)
        img_display.image = img_tk
        path_label.config(text=f"Loaded: {os.path.basename(file_path)}")

# GUI Setup
window = tk.Tk()
window.title("Image Encryptor/Decryptor")
window.geometry("400x400")
window.resizable(False, False)

image_path = ""

title = tk.Label(window, text="Pixel-Based Image Encryptor/Decryptor", font=("Arial", 16, "bold"))
title.pack(pady=10)

load_btn = tk.Button(window, text="Load Image", command=load_image)
load_btn.pack()

path_label = tk.Label(window, text="No image loaded")
path_label.pack(pady=5)

img_display = tk.Label(window)
img_display.pack()

key_label = tk.Label(window, text="Enter Key (0-255):")
key_label.pack(pady=5)

key_entry = tk.Entry(window)
key_entry.pack()

btn_frame = tk.Frame(window)
btn_frame.pack(pady=10)

encrypt_btn = tk.Button(btn_frame, text="Encrypt", bg="green", fg="white", command=lambda: process_image("encrypt"))
encrypt_btn.grid(row=0, column=0, padx=10)

decrypt_btn = tk.Button(btn_frame, text="Decrypt", bg="blue", fg="white", command=lambda: process_image("decrypt"))
decrypt_btn.grid(row=0, column=1, padx=10)

window.mainloop()
