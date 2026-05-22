import os
import shutil

folder_path = input("Enter Folder Path: ")

files = os.listdir(folder_path)

for file in files:

    file_path = os.path.join(folder_path, file)

    # Skip folders
    if os.path.isdir(file_path):
        continue

    # Get extension
    extension = file.split(".")[-1].lower()

    # Folder names
    if extension in ["jpg", "png", "jpeg"]:
        target_folder = "Images"

    elif extension in ["pdf"]:
        target_folder = "PDFs"

    elif extension in ["mp4", "mkv"]:
        target_folder = "Videos"

    elif extension in ["py"]:
        target_folder = "Python_Files"

    elif extension in ["txt"]:
        target_folder = "Text_Files"

    else:
        target_folder = "Others"

    # Create target folder
    target_path = os.path.join(folder_path, target_folder)

    os.makedirs(target_path, exist_ok=True)

    # Move file
    shutil.move(file_path, os.path.join(target_path, file))

print("Files Organized Successfully!")