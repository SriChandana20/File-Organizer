import os
import shutil
from datetime import datetime

# Folder to organize (change if needed)
folder_path = "C:/Users/itssri/Downloads"

# File type categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Others": []
}

def get_category(extension):
    for category, extensions in file_types.items():
        if extension.lower() in extensions:
            return category
    return "Others"

for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    if os.path.isfile(file_path):
        name, ext = os.path.splitext(file)
        category = get_category(ext)

        category_folder = os.path.join(folder_path, category)
        os.makedirs(category_folder, exist_ok=True)

        # Create new name with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        new_name = f"{category}_{timestamp}{ext}"
        new_path = os.path.join(category_folder, new_name)

        shutil.move(file_path, new_path)

print("Files organized successfully!")