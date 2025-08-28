import os, shutil, re
from utils import log_activity

@log_activity
def organize_files(folder_path):
    if not os.path.exists(folder_path):
        print(" Folder not found")
        return

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)
        if os.path.isfile(file_path):
            ext = file.split(".")[-1]
            target_dir = os.path.join(folder_path, ext.upper())
            os.makedirs(target_dir, exist_ok=True)
            shutil.move(file_path, os.path.join(target_dir, file))

    print("✅ Files organized!")
