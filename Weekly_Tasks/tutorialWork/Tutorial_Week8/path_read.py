from pathlib import Path


def main():
    folder = Path("practice_files")

    if not folder.exists():
        print("Missing folder:", folder)
        return

    for file_path in folder.iterdir():
        if file_path.is_file() and file_path.suffix.lower() == ".txt":
            print("Would process:", file_path.name)


main()