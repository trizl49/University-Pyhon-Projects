from datetime import date
from pathlib import Path


def find_text_files(folder):
    if not folder.exists():
        print("Missing folder:", folder) # Works as inteded, outputed the folder that was missing to the terminal
        return None

    text_files = []

    for file_path in folder.iterdir():
        if file_path.is_file() and file_path.suffix.lower() == ".txt":  #added caps to the thing as it would only output lowercase
            text_files.append(file_path)

    return text_files


def write_report(files, output_folder):
    if len(files) == 0:
        print("No text files found")
        # Works as inteded, outputed to terminal "No text files found" on empty folder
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
    # source_folder = Path(__file__).parent / "sample_files"

# Output of the sample_files as the source folder outputted as expected. 
# Under main is documented the output folder and the folder_report.txt file

    # source_folder = Path(__file__).parent / "sample_files_empty"

# Output of an empty folder was intended, at "len(files) == 0" on line 22 comment was added
# Under main in step 2 is what i saw in the terminal 

    # source_folder = Path(__file__).parent / "sample_files_capitalisation"

# Only outputs lowercase .txt files, did not read the .TXT file
# Under main in step 2 is both the before and after outputs before and after the fix

    source_folder = Path(__file__).parent / "source_folder_missing"

# Ran as intended and outputed to the terminal
# Under main in step 2 is the terminal output

    output_folder = Path(__file__).parent / "output"

    text_files = find_text_files(source_folder)

    if text_files is not None:
        write_report(text_files, output_folder)


main()


### Step 1: Run starter folder

# ran correctly and displayed the sample_files contents and displayed message below in the report.txt:

# Folder report
# Created: 2026-09-01

# notes.txt
# tasks.txt

# Total: 2


### Step 2: add additional folders to the tests and record

# The empty folder ran correctly and output to the terminal "no text files found" as intended

# The folder with a .java and a .TXT (caps) only outputted the lowercase .txt file in the report
    # added a fix for this

## Before Fix

# Folder report
# Created: 2026-09-01


# scripting_output.txt

# Total: 1

## After Fix

# Folder report
# Created: 2026-09-01

# scripting_notes.TXT
# scripting_output.txt

# Total: 2


# The missing folder was not found and outputted accordingly to the terminal:
    # Missing folder: c:\usr\KIT101\tutorialWork\week_8_assessment\source_folder_missing





