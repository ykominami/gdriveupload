from authx import Authx
from pydrive2.drive import GoogleDrive

class Gdrive:
  def __init__(self):
    authx = Authx()
    self.auth = authx.auth()
    self.drive = GoogleDrive(self.auth)

  def get_file_list(self):
    file_list = self.drive.ListFile({'q': "'root' in parents and trashed=false"}).GetList()
    return file_list

  def get_file_info(self, file_id):
    file = self.drive.CreateFile({'id': file_id})
    return file
