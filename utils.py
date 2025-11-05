# utils.py
import tkinter as tk
from tkinter import filedialog, messagebox

def choose_file(parent, title="Select file"):
    """Open file dialog to choose file."""
    return filedialog.askopenfilename(parent=parent, title=title)

def save_file_as_suggested(parent, input_path, suffix=".enc", title="Save as"):
    """Ask where to save the output file."""
    from os.path import basename
    default = basename(input_path) + suffix
    return filedialog.asksaveasfilename(parent=parent, title=title, initialfile=default)

def show_info(msg):
    """Show info dialog."""
    messagebox.showinfo("Info", msg)

def show_error(msg):
    """Show error dialog."""
    messagebox.showerror("Error", msg)
