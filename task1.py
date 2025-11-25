import argparse
import shutil
import sys
from pathlib import Path

def parse_args():
    parser = argparse.ArgumentParser(
        description="Recursive copying and sorting of files."
    )
    parser.add_argument(
        "source",
        type=Path,
        help="Source directory"
    )
    parser.add_argument(
        "dest",
        type=Path,
        nargs="?",
        default=Path("dist"),
        help="Target directory"
    )
    return parser.parse_args()

def copy_file(file_path: Path, root_dest: Path):
    try:
        extension = file_path.suffix[1:]
        if not extension:
            extension = "no_extension"

        target_dir = root_dest / extension

        target_dir.mkdir(parents=True, exist_ok=True)

        target_file = target_dir / file_path.name

        shutil.copy2(file_path, target_file)
        print(f"[OK] Copied: {file_path.name} -> {extension}/")

    except PermissionError:
        print(f"[ERROR] Permission denied: {file_path}")
    except OSError as e:
        print(f"[ERROR] OS error {file_path}: {e}")

def recursive_copy(src_path: Path, dest_path: Path):
    try:
        for item in src_path.iterdir():
            if item.is_dir():
                if item.resolve() == dest_path.resolve():
                    continue
                recursive_copy(item, dest_path)
            elif item.is_file():
                copy_file(item, dest_path)

    except PermissionError:
        print(f"[ERROR] Permission denied: {src_path}")
    except FileNotFoundError:
        print(f"[ERROR] Directory not found: {src_path}")
    except OSError as e:
        print(f"[ERROR] OS error {src_path}: {e}")

def main():
    args = parse_args()

    source_path = args.source.resolve()
    dest_path = args.dest.resolve()

    # Перевірка, чи існує вихідна директорія
    if not source_path.exists() or not source_path.is_dir():
        print(f"[ERROR] Source directory '{source_path}' doesn't exist or it is not a folder.")
        sys.exit(1)

    print(f"Starting...")
    print(f"From: {source_path}")
    print(f"Where:   {dest_path}")
    print("-" * 40)

    recursive_copy(source_path, dest_path)

    print("-" * 40)
    print("Finished.")

if __name__ == "__main__":
    main()