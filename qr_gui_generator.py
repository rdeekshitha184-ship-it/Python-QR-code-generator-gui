import tkinter as tk
from tkinter import filedialog, colorchooser, messagebox
from PIL import Image, ImageTk
import qrcode
import os

# ------------- FUNCTIONS -----------------

def choose_color():
    color = colorchooser.askcolor()[1]
    if color:
        color_entry.delete(0, tk.END)
        color_entry.insert(0, color)

def choose_bg_color():
    color = colorchooser.askcolor()[1]
    if color:
        bg_entry.delete(0, tk.END)
        bg_entry.insert(0, color)

def choose_logo():
    path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg")])
    if path:
        logo_entry.delete(0, tk.END)
        logo_entry.insert(0, path)

def generate_qr():
    data = text_entry.get()
    fill_color = color_entry.get()
    back_color = bg_entry.get()
    logo_path = logo_entry.get()

    if not data:
        messagebox.showerror("Error", "Please enter text or a link!")
        return

    # Create QR
    qr = qrcode.QRCode(
        version=4,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    qr_img = qr.make_image(fill_color=fill_color, back_color=back_color).convert("RGB")

    # Add logo
    if os.path.exists(logo_path):
        logo = Image.open(logo_path)

        base_width = 80
        w_percent = base_width / float(logo.size[0])
        h_size = int((float(logo.size[1]) * w_percent))
        logo = logo.resize((base_width, h_size))

        qr_w, qr_h = qr_img.size
        pos = ((qr_w - logo.size[0]) // 2, (qr_h - logo.size[1]) // 2)
        qr_img.paste(logo, pos)

    # Show preview
    global preview_img
    preview_img = ImageTk.PhotoImage(qr_img.resize((200, 200)))
    preview_label.config(image=preview_img)

    # Save
    qr_img.save("qr_output.png")
    messagebox.showinfo("Success", "QR Code generated and saved as qr_output.png")

# ------------- GUI -----------------

root = tk.Tk()
root.title("QR Code Generator")
root.geometry("450x500")
root.config(bg="white")

tk.Label(root, text="QR Code Generator", font=("Arial", 20, "bold"), bg="white").pack(pady=10)

# Text Input
tk.Label(root, text="Enter Text / Link:", bg="white").pack()
text_entry = tk.Entry(root, width=40)
text_entry.pack(pady=5)

# Color Input
tk.Label(root, text="QR Color:", bg="white").pack()
color_entry = tk.Entry(root, width=30)
color_entry.pack()
tk.Button(root, text="Pick Color", command=choose_color).pack(pady=2)

# BG Color Input
tk.Label(root, text="Background Color:", bg="white").pack()
bg_entry = tk.Entry(root, width=30)
bg_entry.pack()
tk.Button(root, text="Pick Background Color", command=choose_bg_color).pack(pady=2)

# Logo Input
tk.Label(root, text="Logo Image (optional):", bg="white").pack()
logo_entry = tk.Entry(root, width=30)
logo_entry.pack()
tk.Button(root, text="Choose Logo", command=choose_logo).pack(pady=2)

# Generate Button
tk.Button(root, text="Generate QR", font=("Arial", 14), bg="black", fg="white", command=generate_qr).pack(pady=10)

# Preview Box
preview_label = tk.Label(root, bg="white")
preview_label.pack(pady=10)

root.mainloop()
