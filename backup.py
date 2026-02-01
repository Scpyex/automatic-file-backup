import os
import shutil

SOURCE_FOLDER = "source"
BACKUP_FOLDER = "backup"

if not os.path.exists(SOURCE_FOLDER):
    os.makedirs(SOURCE_FOLDER)

if not os.path.exists(BACKUP_FOLDER):
    os.makedirs(BACKUP_FOLDER)

files = os.listdir(SOURCE_FOLDER)

for filename in files:
    source_path = os.path.join(SOURCE_FOLDER, filename)
    backup_path = os.path.join(BACKUP_FOLDER, filename)

    if os.path.isfile(source_path):
        shutil.copy2(source_path, backup_path)

print("Backup completed successfully.")
