import os
from dotenv import load_dotenv

# 環境変数を読み込み
load_dotenv()

# Google Meet API設定
GOOGLE_MEET_API_SCOPES = [
    'https://www.googleapis.com/auth/calendar',
    'https://www.googleapis.com/auth/calendar.events'
]

# OAuth認証設定
CLIENT_SECRETS_FILE = 'client_secrets.json'
TOKEN_FILE = 'token.json'

# Google Workspace設定
CALENDAR_ID = 'primary'  # プライマリカレンダーを使用

# 環境変数から取得（設定されている場合）
GOOGLE_CLIENT_ID = os.getenv('GOOGLE_CLIENT_ID')
GOOGLE_CLIENT_SECRET = os.getenv('GOOGLE_CLIENT_SECRET') 