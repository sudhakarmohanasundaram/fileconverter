import os
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from PIL import Image
import fitz
from docx import Document
from reportlab.pdfgen import canvas


def convert_file():
    file_path = filedialog.askopenfilename(title="Select File")

    if not file_path:
        return

    ext = os.path.splitext(file_path)[1].lower()

    target_ext = simpledialog.askstring(
        "Output Format",
        "Enter target format:\njpg / png / pdf / txt"
    )

    if not target_ext:
        return

    target_ext = target_ext.lower()

    save_path = filedialog.asksaveasfilename(
        defaultextension=f".{target_ext}",
        filetypes=[(f"{target_ext.upper()} files", f"*.{target_ext}")]
    )

    if not save_path:
        return

    try:

        # ---------------- IMAGE FILES ----------------
        if ext in [".jpg", ".jpeg", ".png", ".bmp", ".webp"]:

            img = Image.open(file_path)

            if target_ext == "pdf":
                img.convert("RGB").save(save_path)

            elif target_ext in ["jpg", "jpeg", "png", "bmp", "webp"]:
                img.save(save_path)

            else:
                raise Exception("Unsupported image conversion")

        # ---------------- PDF TO IMAGE ----------------
        elif ext == ".pdf":

            pdf = fitz.open(file_path)
            page = pdf.load_page(0)
            pix = page.get_pixmap()

            if target_ext in ["jpg", "png"]:
                pix.save(save_path)
            else:
                raise Exception("PDF supports only jpg/png output")

        # ---------------- TXT TO PDF ----------------
        elif ext == ".txt":

            if target_ext == "pdf":
                c = canvas.Canvas(save_path)

                with open(file_path, "r", encoding="utf-8") as f:
                    lines = f.readlines()

                y = 800
                for line in lines:
                    c.drawString(50, y, line.strip())
                    y -= 20

                c.save()
            else:
                raise Exception("TXT supports only PDF output")

        # ---------------- DOCX TO TXT ----------------
        elif ext == ".docx":

            if target_ext == "txt":
                doc = Document(file_path)

                with open(save_path, "w", encoding="utf-8") as f:
                    for para in doc.paragraphs:
                        f.write(para.text + "\n")
            else:
                raise Exception("DOCX supports only TXT output")

        else:
            raise Exception("Unsupported file type")

        messagebox.showinfo("Success", "Conversion completed successfully ✅")

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ---------------- GUI ----------------
root = tk.Tk()
root.title("Universal File Converter Pro")
root.geometry("460x260")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Universal File Converter Pro",
    font=("Arial", 16, "bold")
)
title.pack(pady=20)

desc = tk.Label(
    root,
    text="Supports PDF, Images, TXT, DOCX",
    font=("Arial", 10)
)
desc.pack(pady=5)

convert_btn = tk.Button(
    root,
    text="Select File and Convert",
    width=25,
    height=2,
    command=convert_file
)
convert_btn.pack(pady=20)

exit_btn = tk.Button(
    root,
    text="Exit",
    width=25,
    height=2,
    command=root.quit
)
exit_btn.pack(pady=10)

root.mainloop()