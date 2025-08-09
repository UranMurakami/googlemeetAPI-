import os
import json
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from config import GOOGLE_MEET_API_SCOPES, CLIENT_SECRETS_FILE, TOKEN_FILE

class GoogleMeetAuth:
    """Google Meet APIの認証を管理するクラス"""
    
    def __init__(self):
        self.creds = None
        self.service = None
    
    def authenticate(self):
        """OAuth認証を実行し、Google Calendar APIサービスを取得"""
        
        # トークンファイルが存在する場合は読み込み
        if os.path.exists(TOKEN_FILE):
            self.creds = Credentials.from_authorized_user_file(TOKEN_FILE, GOOGLE_MEET_API_SCOPES)
        
        # 有効な認証情報がない場合、または期限切れの場合
        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                self.creds.refresh(Request())
            else:
                # クライアントシークレットファイルから認証フローを開始
                if not os.path.exists(CLIENT_SECRETS_FILE):
                    raise FileNotFoundError(
                        f"クライアントシークレットファイル '{CLIENT_SECRETS_FILE}' が見つかりません。"
                        "Google Cloud Consoleからダウンロードしてください。"
                    )
                
                flow = InstalledAppFlow.from_client_secrets_file(
                    CLIENT_SECRETS_FILE, GOOGLE_MEET_API_SCOPES)

                # 環境変数でコンソール方式を強制
                force_console = os.getenv("OAUTH_CONSOLE") == "1" or os.getenv("OAUTH_FLOW") == "console"

                if force_console:
                    print("コンソール方式で認証を実行します（OAUTH_CONSOLE / OAUTH_FLOW による指定）。")
                    self.creds = flow.run_console()
                else:
                    # まずローカルサーバー方式を試す。失敗時はコンソール方式にフォールバック
                    try:
                        self.creds = flow.run_local_server(
                            host="localhost",
                            port=0,
                            open_browser=True,
                            authorization_prompt_message=(
                                "ブラウザで以下のURLを開いて認証してください:\n{url}\n"
                            ),
                            success_message=(
                                "認証が完了しました。このウィンドウは閉じて構いません。"
                            ),
                        )
                    except Exception as err:
                        print("ローカルサーバー方式での認証に失敗しました。コンソール方式に切り替えます。理由:", str(err))
                        self.creds = flow.run_console()
            
            # 認証情報をファイルに保存
            with open(TOKEN_FILE, 'w') as token:
                token.write(self.creds.to_json())
        
        # Google Calendar APIサービスを構築
        self.service = build('calendar', 'v3', credentials=self.creds)
        return self.service
    
    def get_service(self):
        """認証済みのサービスを取得"""
        if not self.service:
            self.authenticate()
        return self.service 