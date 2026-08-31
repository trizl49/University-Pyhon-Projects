from datetime import date
from pathlib import Path


def find_text_files(folder):
    if not folder.exists():
        print("Missing folder:", folder)
        return None

    text_files = []

    for file_path in folder.iterdir():
        if file_path.is_file() and file_path.suffix == ".txt":
            text_files.append(file_path)

    return text_files


def write_report(files, output_folder):
    if len(files) == 0:
        print("No text files found")
        return

    output_folder.mkdir(exist_ok=True)
    report_file = output_folder / "folder_report.txt"

    with open(report_file, "w", encoding="utf-8") as file:
        file.write("Folder report\n")
        file.write("Created: " + date.today().isoformat() + "\n\n")

        for file_path in files:
            file.write(file_path.name + "\n")

        file.write("\nTotal: " + str(len(files)) + "\n")

    print("Report written to:", report_file)


def main():
    source_folder = Path(__file__).parent / "sample_files"
    output_folder = Path(__file__).parent / "output"
    text_files = find_text_files(source_folder)

    if text_files is not None:
        write_report(text_files, output_folder)


main()
