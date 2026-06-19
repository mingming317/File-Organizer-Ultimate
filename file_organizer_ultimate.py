import tkinter as tk
from tkinter import filedialog, messagebox
import os
import shutil
from datetime import datetime

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Videos": [".mp4", ".avi", ".mov", ".mkv"],
    "Documents": [".docx", ".doc", ".txt"],
    "PDFs": [".pdf"],
    "Excel": [".xlsx", ".xls", ".csv"],
    "Archives": [".zip", ".rar", ".7z"],
    "Code": [".py", ".js", ".html", ".css"]
}

selected_folder = ""

def select_folder():
    global selected_folder

    folder = filedialog.askdirectory()

    if folder:
        selected_folder = folder

        folder_label.config(text=folder)

        count_files()


def count_files():
    if not selected_folder:
        return

    total = 0

    for item in os.listdir(selected_folder):
        if os.path.isfile(os.path.join(selected_folder, item)):
            total += 1

    total_files_label.config(
        text=f"Files Found: {total}"
    )


def organize_files():

    if not selected_folder:
        messagebox.showerror(
            "Error",
            "Please select a folder first."
        )
        return

    moved_files = 0

    log_folder = os.path.join(
        selected_folder,
        "logs"
    )

    os.makedirs(log_folder, exist_ok=True)

    log_file = os.path.join(
        log_folder,
        f"log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    )

    with open(log_file, "w", encoding="utf-8") as log:

        for file in os.listdir(selected_folder):

            file_path = os.path.join(
                selected_folder,
                file
            )

            if os.path.isdir(file_path):
                continue

            extension = os.path.splitext(file)[1].lower()

            destination_folder = "Others"

            for category, extensions in FILE_TYPES.items():

                if extension in extensions:
                    destination_folder = category
                    break

            destination_path = os.path.join(
                selected_folder,
                destination_folder
            )

            os.makedirs(
                destination_path,
                exist_ok=True
            )

            shutil.move(
                file_path,
                os.path.join(
                    destination_path,
                    file
                )
            )

            log.write(
                f"{file} -> {destination_folder}\n"
            )

            moved_files += 1

    result_label.config(
        text=f"Successfully Organized {moved_files} Files"
    )

    count_files()

    messagebox.showinfo(
        "Success",
        f"{moved_files} files organized successfully."
    )


def open_folder():

    if selected_folder:
        os.startfile(selected_folder)


root = tk.Tk()

root.title(
    "File Organizer Ultimate Pro"
)

root.geometry("800x600")

root.configure(bg="#1e1e1e")

title = tk.Label(
    root,
    text="File Organizer Ultimate Pro",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="#1e1e1e"
)

title.pack(pady=20)

folder_button = tk.Button(
    root,
    text="Select Folder",
    width=20,
    command=select_folder
)

folder_button.pack()

folder_label = tk.Label(
    root,
    text="No folder selected",
    wraplength=700,
    fg="white",
    bg="#1e1e1e"
)

folder_label.pack(pady=10)

total_files_label = tk.Label(
    root,
    text="Files Found: 0",
    font=("Arial", 12),
    fg="white",
    bg="#1e1e1e"
)

total_files_label.pack()

organize_button = tk.Button(
    root,
    text="Organize Files",
    width=20,
    command=organize_files
)

organize_button.pack(pady=10)

open_button = tk.Button(
    root,
    text="Open Folder",
    width=20,
    command=open_folder
)

open_button.pack()

result_label = tk.Label(
    root,
    text="Ready",
    font=("Arial", 12),
    fg="#00ff99",
    bg="#1e1e1e"
)

result_label.pack(pady=20)

footer = tk.Label(
    root,
    text="Built with Python",
    fg="gray",
    bg="#1e1e1e"
)

footer.pack(side="bottom", pady=10)

root.mainloop()