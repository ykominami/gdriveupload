from gdrive import Gdrive
import json

gdrive = Gdrive()
file_list = gdrive.get_file_list()
# exit(0)
# Google Driveのルートフォルダにあるファイルリストを取得して表示します
# 'q': 'root' in parents and trashed=false は、ゴミ箱になく、ルートフォルダ直下にあるファイルやフォルダを対象にする、という意味のクエリです
#file_list = drive.ListFile({'q': "'root' in parents and trashed=false"}).GetList()

print("ルートフォルダのファイルとフォルダ:")
for file1 in file_list:
    print('title: %s, id: %s' % (file1['title'], file1['id']))
    # print(file1)

# file_listをJSON形式に変換してファイルに出力
json_output = json.dumps(file_list, ensure_ascii=False, indent=2)
with open('filelist_output.json', 'w', encoding='utf-8') as f:
    f.write(json_output)

print(f"\nファイルリストをJSON形式で 'filelist_output.json' に保存しました。")