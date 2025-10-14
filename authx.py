# 必要なライブラリをインポートします
from pydrive2.auth import GoogleAuth
import os

class Authx:
    def __init__(self):
        self.credentials_file = "credentials.json"
        self.settings_file = "settings.yaml"

    def auth(self):
        need_save_credentails_file = false
        self.gauth = GoogleAuth(settings_file=self.settings_file)
        if self.gauth.credentials is None:
            if self.credentials_file is None:
                print("credentials_fileがNoneです。新しい認証を開始します。")
                self.gauth.LocalWebserverAuth()
                need_save_credentails_file = True
            elif os.path.exists(self.credentials_file):
                print(f'A3 Exists credentials_file={self.credentials_file}')
                success = self.gauth.LoadCredentialsFile(self.credentials_file)
                if success:
                    print("認証情報の読み込みに成功しました")
                else:
                    print("認証情報の読み込みに失敗しました。新しい認証を開始します。")
                    self.gauth.LocalWebserverAuth()
                    need_save_credentails_file = True
            else:
                print(f'A5 Not Exists credentials_file={self.credentials_file}')
                self.gauth.LocalWebserverAuth()

        else:
            pass
            print(f"A6 6 gauth.credentials.access_token_expired={gauth.credentials.access_token_expired}")


        if self.gauth.access_token_expired:
            xattr = getattr(self.gauth, "auth_method", False)
            # print(f"1 xattr={xattr}")
            if xattr == "service":
                print(f"1-2")
                self.gauth.ServiceAuth()
            else:
                print(f"1-3")
                self.gauth.LocalWebserverAuth()
                # self.gauth.SaveCredentialsFile(self.credentials_file)
                need_save_credentails_file = True

        if need_save_credentails_file:
            self.gauth.SaveCredentialsFile(self.credentials_file)
            print("認証情報をファイルに保存しました")
            print(f"A4 gauth.credentials={self.gauth.credentials}")


        print(f"1 self.gauth.credentialsrefresh_token={self.gauth.credentials.refresh_token}")
        print(f"1 self.gauth.client_config={self.gauth.client_config}")

        # ローカルWebサーバーを使って認証を行います
        # 初回実行時、ブラウザが開き、認証を求められます
        # 認証が完了すると、creds.jsonというファイルが生成され、
        # 次回からは自動で認証が完了します
        if self.gauth.credentials is None:
            print(f"2 credentials_file: {self.credentials_file}")
            if self.credentials_file is None:
                print("credentials_fileがNoneです。新しい認証を開始します。")
                self.gauth.LocalWebserverAuth()
                self.gauth.SaveCredentialsFile("credentials.json")
                self.credentials_file = "credentials.json"
            elif os.path.exists(self.credentials_file):
                print(f'3 Exists credentials_file={self.credentials_file}')
                success = self.gauth.LoadCredentialsFile(self.credentials_file)
                if success:
                    print("認証情報の読み込みに成功しました")
                else:
                    print("認証情報の読み込みに失敗しました。新しい認証を開始します。")
                    self.gauth.LocalWebserverAuth()
                    self.gauth.SaveCredentialsFile(self.credentials_file)
                print(f"4 gauth.credentials={self.gauth.credentials}")
            else:
                print(f'5 Not Exists credentials_file={self.credentials_file}')
                self.gauth.LocalWebserverAuth()
                self.gauth.SaveCredentialsFile(self.credentials_file)


        # 認証済みのGoogleAuthオブジェクトを使ってGoogleDriveオブジェクトを作成します
        return self.gauth
