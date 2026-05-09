import os
import shutil

source_folder = "/home/sabari/CodeAlpha/ImagesMoving/source_images"
destination_folder = "/home/sabari/CodeAlpha/ImagesMoving/moved_images"

os.makedirs(destination_folder, exist_ok=True)

jpg_files = [f for f in os.listdir(source_folder) if f.endswith(".jpg") or f.endswith(".jpeg")]

if not jpg_files:
    print("No JPG files found in the source folder.")
else:
    for filename in jpg_files:
        src_path = os.path.join(source_folder, filename)
        dest_path = os.path.join(destination_folder, filename)
        shutil.move(src_path, dest_path)
        print(f"Moved: {filename}")

    print(f"\nDone! {len(jpg_files)} file(s) moved to '{destination_folder}'.")