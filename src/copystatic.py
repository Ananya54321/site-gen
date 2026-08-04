import os
import shutil


def copy_static():
    source = "static"
    destination = "public"

    # Delete destination if it exists
    if os.path.exists(destination):
        shutil.rmtree(destination)

    # Create destination
    os.mkdir(destination)

    copy_directory(source, destination)


def copy_directory(source, destination):
    for item in os.listdir(source):
        source_path = os.path.join(source, item)
        dest_path = os.path.join(destination, item)

        if os.path.isfile(source_path):
            print(f"Copying {source_path} -> {dest_path}")
            shutil.copy(source_path, dest_path)
        else:
            os.mkdir(dest_path)
            copy_directory(source_path, dest_path)
