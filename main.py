from pydrive.auth import GoogleAuth
from pydrive.drive import GoogleDrive
import os
import jsonf
from dotenv import load_dotenv

def curdir():
  print(os.getcwd())

def upload_folder(local_folder):
    gauth = GoogleAuth()
    gauth.LocalWebserverAuth()
    drive = GoogleDrive(gauth)

    for filename in os.listdir(local_folder):
        f = drive.CreateFile({'title': filename})
        f.SetContentFile(os.path.join(local_folder, filename))
        f.Upload()
        print(f'Uploaded: {filename}')

if __name__ == "__main__":
    load_dotenv()
    local_folder = os.getenv("UPLOAD_DIR")
    curdir()

    jsonf.makeAuth()

    upload_folder(local_folder)

