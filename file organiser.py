import os
import shutil


def organize_files(folder_path):
    file_types = {
        "Images": [".jpg", ".jpeg", ".png"],
        "Documents": [".pdf", ".docx", ".txt"],
        "Videos": [".mp4", ".mov"],
        "CSV": [".csv"],
        "Others": []
    }

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            ext = os.path.splitext(file)[1].lower()

            moved = False
            for category, extensions in file_types.items():
                if ext in extensions:
                    category_folder = os.path.join(folder_path, category)
                    os.makedirs(category_folder, exist_ok=True)
                    shutil.move(file_path, os.path.join(category_folder, file))
                    moved = True
                    break

            if not moved:
                other_folder = os.path.join(folder_path, "Others")
                os.makedirs(other_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(other_folder, file))


if __name__ == "__main__":
    organize_files("sample_folder")
