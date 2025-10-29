import os
import shutil
import tkinter as tk
from tkinter import filedialog


# Define file type categories
CATEGORIES = {
    "Images": [".png", ".jpg", ".jpeg", ".gif", ".bmp", ".svg"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".flv"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Music": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Scripts": [".py", ".js", ".html", ".css", ".sh"],
    "Others": []
}


def get_category(file_name):
    ext = os.path.splitext(file_name)[1].lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"


def organize_files(folder_path):
    if not os.path.exists(folder_path):
        print("❌ Folder does not exist.")
        return

    files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]

    if not files:
        print("📭 No files found in the directory.")
        return

    for file in files:
        file_path = os.path.join(folder_path, file)
        category = get_category(file)
        category_folder = os.path.join(folder_path, category)

        os.makedirs(category_folder, exist_ok=True)

        try:
            shutil.move(file_path, os.path.join(category_folder, file))
            print(f"✅ Moved: {file} → {category}/")
        except Exception as e:
            print(f"⚠️ Could not move {file}: {e}")

    print("\n🎉 All files have been organized successfully!")


def main():
    print("📂 Python File Organizer (with Folder Picker)")

    # Hide the main Tkinter window
    root = tk.Tk()
    root.withdraw()

    # Open folder selection dialog
    folder_path = filedialog.askdirectory(title="Select a folder to organize")

    if not folder_path:
        print("❌ No folder selected.")
        return

    print(f"📁 Selected Folder: {folder_path}\n")
    organize_files(folder_path)


if __name__ == "__main__":
    main()
