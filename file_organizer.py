import os
import sys
import shutil
from pathlib import Path

def organize(source_dir):
    

    file_type = {'Images': ['.jpg','.png'],
                 'Documents': ['.pdf','.doc','.docx','.txt','.md','.odt'],
                 'Spreadsheets': ['.xls','.csv'],
                 'Presentations': ['.ppt','.pptx'],
                 'Music':['.mp3','.wav'],
                 'Videos':['.mp4','.mov'],
                 'Code': ['.py','.c','.cpp']
                 }

    dir_path = Path(source_dir)
     
    for file in dir_path.iterdir():
        if file.is_file():
            file_ext = file.suffix.lower()
            matched = False
            for folder, exts in file_type.items():
                if file_ext in exts:
                    dest_dir = dir_path / folder
                    dest_dir.mkdir(parents=True,exist_ok=True)
                    shutil.move(str(file),dest_dir)
                    print("Moved", file.name, "->", folder)
                    matched = True
                    break
            if not matched:
                dest_dir = dir_path / "Misc" 
                dest_dir.mkdir(parents=True,exist_ok=True)
                shutil.move(str(file),dest_dir)
                print("Moved", file.name, "->", "Misc")

if __name__ == "__main__": 
    if len(sys.argv) != 2:
        print("Usage: file_organizer.py <directory>")
        sys.exit(1)

    organize(sys.argv[1])
