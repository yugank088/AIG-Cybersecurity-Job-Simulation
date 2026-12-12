from zipfile import ZipFile, BadZipFile
from pathlib import Path
from getpass import getpass
def recover_file(zip_path, password):
    try:
        with ZipFile(zip_path) as archive:
            output = Path("recovered")
            output.mkdir(exist_ok=True)
            for file in archive.infolist():
                if not file.is_dir():
                    data = archive.read(file, pwd=password.encode())
                    destination = output / Path(file.filename).name
                    destination.write_bytes(data)
            print("File recovered successfully!")
    except RuntimeError:
        print("Incorrect password or encryption error.")
    except FileNotFoundError:
        print("ZIP file not found.")
    except BadZipFile:
        print("Invalid ZIP file.")
if __name__ == "__main__":
    zip_path = input("Enter ZIP file name: ")
    password = getpass("Enter password: ")
    recover_file(zip_path, password)
