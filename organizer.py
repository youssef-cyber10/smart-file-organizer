import os
import shutil

# قائمة بأنواع الملفات وامتداداتها
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".mov", ".avi"],
    "Archives": [".zip", ".rar"]
}

def organize_folder(folder_path):
    """
    Organizes files in the given folder into subfolders
    based on their file type (Images, Documents, Videos, Archives).
    """
    if not os.path.exists(folder_path):
        print(f"Error: The path {folder_path} does not exist.")
        return

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path):
            ext = os.path.splitext(filename)[1].lower()

            for category, extensions in file_types.items():
                if ext in extensions:
                    category_folder = os.path.join(folder_path, category)
                    os.makedirs(category_folder, exist_ok=True)
                    shutil.move(file_path, os.path.join(category_folder, filename))
                    print(f"Moved: {filename} -> {category}")
                    break


if __name__ == "__main__":
    # Example usage:
    # Replace this path with the folder you want to organize
    target_folder = input("Enter the folder path you want to organize: ")
    organize_folder(target_folder)
    print("Done organizing!")
