import re
from pathlib import Path
import shutil

#DWNLD_DIR = Path.home() / "Downloads"

DWNLD_DIR = Path(r"D:\Gebruikers\lucas\Downloads")

ACTIONS = 0
COUNTER = 1

def update_counter():
    global COUNTER
    COUNTER += 1
    return COUNTER-1

def organize_files_by_extension(extension):
    global ACTIONS
    ext_dir = DWNLD_DIR/extension
    if not ext_dir.exists():
            print(f"\tCreating directory for {extension} files.")
            ext_dir.mkdir()
            ACTIONS += 1

    for file in DWNLD_DIR.glob(f'*.{extension}'):
        clean_name = re.sub(r" \(\d+\)$", "", file.stem)
        dst_path = ext_dir/ f"{clean_name}{file.suffix}"
        amount = 1
        while dst_path.exists():
            dst_path = ext_dir/f"{clean_name} ({amount}){file.suffix}"
            amount += 1

        if amount >= 1:
            print(f'\tRenamed "{file.stem}" to "{dst_path.stem}".')
            ACTIONS += 1

        shutil.move(file, dst_path)
        print(f'\tMoving file "{dst_path.name}" to the {extension} folder')
        ACTIONS += 1

def remove_directory(path: Path):
    global ACTIONS

    for dir in path.iterdir():
        if dir.is_dir():
            remove_directory(dir)

    files = [f for f in path.iterdir() if f.is_file()]
    dirs = [d for d in path.iterdir() if d.is_dir()]

    if not files and not dirs and path != DWNLD_DIR:
        path.rmdir()
        print(f'{update_counter()}: {path.name}')
        print('\tRemoved empty folder.')
        ACTIONS += 1
        return    
    
    if dirs == [] and all(f.stat().st_size == 0 for f in files):
        for f in files:
            f.unlink()
        path.rmdir()
        print(f'{update_counter()}: {path.name}')
        print('\tRemoved folder with all empty files.')
        ACTIONS += 1
        return

def remove_directories():
    remove_directory(DWNLD_DIR)

    if ACTIONS == 0:
        print("No eligible files were found.")


EXTENSIONS = sorted({file.suffix.lstrip('.') for file in DWNLD_DIR.iterdir() if file.is_file()})

print("\nStarting file organization in Downloads folder...")
print("-" * 50)

for i, ext in enumerate(EXTENSIONS, start=1):
    print(f'{update_counter()}: {ext}')
    organize_files_by_extension(ext)

remove_directories()  

print("-" * 50)
print(f"File organization complete. There {'were' if ACTIONS != 1 else 'was'} {ACTIONS} action{'s' if ACTIONS != 1 else ''} taken.\n")
