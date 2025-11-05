# main.py
import tkinter as tk
from tkinter import ttk, simpledialog
import os
from crypto import encrypt_file, decrypt_file
from utils import choose_file, save_file_as_suggested, show_info, show_error

APP_TITLE = "Advanced Encryption Tool (AES-256)"

class EncryptionApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("520x300")
        self.resizable(False, False)
        self.file_path = None
        self.create_widgets()

    def create_widgets(self):
        frm = ttk.Frame(self, padding=16)
        frm.pack(fill='both', expand=True)

        ttk.Label(frm, text="Select file to encrypt or decrypt:", font=("Segoe UI", 10)).pack(anchor='w')
        self.file_entry = ttk.Entry(frm, width=60)
        self.file_entry.pack(pady=(6, 4), anchor='w')

        btn_frame = ttk.Frame(frm)
        btn_frame.pack(fill='x', pady=6)
        ttk.Button(btn_frame, text="Browse", command=self.browse).pack(side='left')
        ttk.Button(btn_frame, text="Clear", command=self.clear).pack(side='left', padx=6)

        ttk.Label(frm, text="Password (used to derive encryption key):", font=("Segoe UI", 10)).pack(anchor='w', pady=(10,0))
        self.pw_entry = ttk.Entry(frm, show="*", width=40)
        self.pw_entry.pack(anchor='w', pady=6)

        action_frame = ttk.Frame(frm)
        action_frame.pack(pady=(12,0))
        ttk.Button(action_frame, text="Encrypt", command=self.encrypt).pack(side='left', padx=8)
        ttk.Button(action_frame, text="Decrypt", command=self.decrypt).pack(side='left', padx=8)

        self.status = ttk.Label(frm, text="Ready", foreground="green")
        self.status.pack(anchor='w', pady=(16,0))

    def browse(self):
        p = choose_file(self, "Select a file")
        if p:
            self.file_path = p
            self.file_entry.delete(0, tk.END)
            self.file_entry.insert(0, p)

    def clear(self):
        self.file_entry.delete(0, tk.END)
        self.pw_entry.delete(0, tk.END)
        self.status.config(text="Ready", foreground="green")
        self.file_path = None

    def get_password(self):
        pw = self.pw_entry.get()
        if not pw:
            pw = simpledialog.askstring("Password Required", "Enter password:")
        return pw

    def encrypt(self):
        try:
            if not self.file_entry.get():
                show_error("Choose a file to encrypt.")
                return
            password = self.get_password()
            if not password:
                return
            infile = self.file_entry.get()
            outfile = save_file_as_suggested(self, infile, suffix=".enc", title="Save encrypted file as")
            if not outfile:
                return
            self.status.config(text="Encrypting...", foreground="orange")
            self.update_idletasks()
            encrypt_file(infile, outfile, password)
            self.status.config(text=f"Encrypted → {os.path.basename(outfile)}", foreground="green")
            show_info("Encryption successful!")
        except Exception as e:
            self.status.config(text="Error", foreground="red")
            show_error(f"Encryption failed:\n{str(e)}")

    def decrypt(self):
        try:
            if not self.file_entry.get():
                show_error("Choose a file to decrypt.")
                return
            password = self.get_password()
            if not password:
                return
            infile = self.file_entry.get()
            outfile = save_file_as_suggested(self, infile.replace(".enc",""), suffix=".dec", title="Save decrypted file as")
            if not outfile:
                return
            self.status.config(text="Decrypting...", foreground="orange")
            self.update_idletasks()
            decrypt_file(infile, outfile, password)
            self.status.config(text=f"Decrypted → {os.path.basename(outfile)}", foreground="green")
            show_info("Decryption successful!")
        except Exception as e:
            self.status.config(text="Error", foreground="red")
            show_error(f"Decryption failed:\n{str(e)}")

if __name__ == "__main__":
    app = EncryptionApp()
    app.mainloop()
