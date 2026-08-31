from pathlib import Path


def rename_drafts(folder, dry_run):
    if not folder.exists():
        print("Missing folder:", folder)
        return

    for file_path in folder.glob("*_draft.txt"):
        new_name = file_path.name.replace("_draft.txt", "_final.txt")
        new_file = folder / new_name

        if dry_run:
            # TODO: Print the old and new filename.
            pass
        else:
            # TODO: Rename file_path to new_file.
            pass


def main():
    folder = Path(__file__).parent / "practice_files"
    rename_drafts(folder, dry_run=True)


main()
