import tkinter as tk
from tkinter import filedialog, messagebox
import os

def process_files(directory, mode):
    for root, dirs, files in os.walk(directory):
        for filename in files:
            old_path = os.path.join(root, filename)
            if mode == "text" and not filename.endswith(".txt"):
                new_path = old_path + ".txt"
            elif mode == "detext" and filename.endswith(".txt"):
                new_path = old_path[:-4]  # remove ".txt"
            else:
                continue
            try:
                os.rename(old_path, new_path)
            except Exception as e:
                print(f"Error renaming {old_path}: {e}")

def browse_directory():
    folder = filedialog.askdirectory()
    if folder:
        directory_var.set(folder)

def run_processing():
    directory = directory_var.get()
    if not directory or not os.path.isdir(directory):
        messagebox.showerror("Error", "Please select a valid folder.")
        return
    selected_mode = mode_var.get()
    if selected_mode not in ["text", "detext"]:
        messagebox.showerror("Error", "Please select a mode (Text or DeText).")
        return
    process_files(directory, selected_mode)
    messagebox.showinfo("Done", "Files were successfully processed.")

# --- GUI ---
root = tk.Tk()
root.title("Text ↔ DeText Tool")

mode_var = tk.StringVar()
directory_var = tk.StringVar()

tk.Label(root, text="Select a mode:").pack(anchor="w", padx=10, pady=(10, 0))
tk.Radiobutton(root, text="Add .txt to filenames", variable=mode_var, value="text").pack(anchor="w", padx=20)
tk.Radiobutton(root, text="Remove .txt from filenames", variable=mode_var, value="detext").pack(anchor="w", padx=20)

tk.Label(root, text="Choose a directory:").pack(anchor="w", padx=10, pady=(10, 0))
tk.Entry(root, textvariable=directory_var, width=50).pack(padx=10)
tk.Button(root, text="Browse...", command=browse_directory).pack(pady=5)

tk.Button(root, text="Start processing", command=run_processing).pack(pady=10)

root.mainloop()
