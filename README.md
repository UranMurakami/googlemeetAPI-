# Google Meet API ミーティング作成ツール

Google Workspaceアカウントを使用して、Google Meet APIを通じてオンラインミーティングを作成し、参加リンクを生成するPythonスクリプトです。

## 機能

- ✅ Google Meetミーティングの作成
- ✅ 参加リンクの生成
- ✅ 参加者の招待
- ✅ ミーティング情報の取得・更新・削除
- ✅ OAuth認証によるセキュアなアクセス

## セットアップ手順

### 1. 必要なパッケージのインストール

```bash
pip install -r requirements.txt
```

### 2. Google Cloud Consoleでの設定

1. [Google Cloud Console](https://console.cloud.google.com/)にアクセス
2. 新しいプロジェクトを作成または既存のプロジェクトを選択
3. Google Calendar APIを有効化
4. OAuth 2.0クライアントIDを作成
   - アプリケーションの種類: デスクトップアプリケーション
   - 名前: 任意の名前（例: "Google Meet Tool"）
5. クライアントシークレットファイル（JSON）をダウンロード
6. ダウンロードしたファイルを `client_secrets.json` としてプロジェクトルートに配置

### 3. 環境変数の設定（オプション）

`.env` ファイルを作成して以下の内容を設定：

```
GOOGLE_CLIENT_ID=your_client_id_here
GOOGLE_CLIENT_SECRET=your_client_secret_here
```

## 使用方法

### 基本的な使用方法

```bash
python main.py
```

初回実行時は、ブラウザが開いてGoogleアカウントでの認証が求められます。

### サンプルミーティングの作成

```bash
python main.py --sample
```

### プログラムからの使用例

```python
from meet_manager import GoogleMeetManager
from datetime import datetime, timedelta

# Google Meet Managerを初期化
meet_manager = GoogleMeetManager()

# ミーティングを作成
meeting_info = meet_manager.create_meeting(
    summary="プロジェクト会議",
    description="週次プロジェクト進捗確認",
    start_time=datetime.now() + timedelta(hours=1),
    duration_minutes=90,
    attendees=["colleague1@example.com", "colleague2@example.com"]
)

print(f"参加リンク: {meeting_info['join_url']}")
```

## ファイル構成

```
googlemeet/
├── main.py              # メイン実行ファイル
├── meet_manager.py      # Google Meet管理クラス
├── auth.py              # OAuth認証処理
├── config.py            # 設定ファイル
├── requirements.txt     # 依存関係
├── README.md           # このファイル
├── client_secrets.json # Google Cloud Consoleからダウンロード（要配置）
└── token.json          # 認証トークン（自動生成）
```

## API機能

### GoogleMeetManager クラス

#### create_meeting()
ミーティングを作成し、参加リンクを生成

**パラメータ:**
- `summary`: ミーティングタイトル
- `description`: 説明（オプション）
- `start_time`: 開始時刻（datetimeオブジェクト）
- `duration_minutes`: ミーティング時間（分）
- `attendees`: 参加者のメールアドレスリスト
- `timezone`: タイムゾーン（デフォルト: "Asia/Tokyo"）

**戻り値:**
```python
{
    'id': 'イベントID',
    'summary': 'ミーティングタイトル',
    'description': '説明',
    'start_time': '開始時刻',
    'end_time': '終了時刻',
    'meet_link': 'Google Meetリンク',
    'join_url': '参加リンク',
    'conference_id': '会議ID',
    'html_link': 'カレンダーリンク'
}
```

#### get_meeting_info(event_id)
既存のミーティング情報を取得

#### update_meeting(event_id, **kwargs)
ミーティング情報を更新

#### delete_meeting(event_id)
ミーティングを削除

## 注意事項

- Google Workspaceアカウントが必要です
- 初回実行時はOAuth認証が必要です
- `client_secrets.json` ファイルは必ず配置してください
- 生成された `token.json` は安全に保管してください

## トラブルシューティング

### よくあるエラー

1. **"クライアントシークレットファイルが見つかりません"**
   - `client_secrets.json` が正しく配置されているか確認

2. **"Google Calendar APIが有効になっていません"**
   - Google Cloud ConsoleでGoogle Calendar APIを有効化

3. **認証エラー**
   - `token.json` を削除して再認証を実行

## ライセンス

このプロジェクトはMITライセンスの下で公開されています。 