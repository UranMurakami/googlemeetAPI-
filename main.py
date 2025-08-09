#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Google Meet APIを使用したオンラインミーティング作成スクリプト
"""

from datetime import datetime, timedelta
from meet_manager import GoogleMeetManager
import json

def main():
    """メイン実行関数"""
    print("=== Google Meet ミーティング作成ツール ===")
    
    try:
        # Google Meet Managerを初期化
        meet_manager = GoogleMeetManager()
        
        # ミーティング情報を入力
        print("\nミーティング情報を入力してください:")
        summary = input("ミーティングタイトル: ").strip()
        if not summary:
            summary = "テストミーティング"
        
        description = input("説明（オプション）: ").strip()
        
        # 開始時刻の設定
        start_option = input("開始時刻を設定しますか？ (y/n, デフォルト: n): ").strip().lower()
        start_time = None
        if start_option == 'y':
            try:
                date_str = input("開始日時 (YYYY-MM-DD HH:MM 形式, 例: 2024-01-15 14:00): ").strip()
                start_time = datetime.strptime(date_str, "%Y-%m-%d %H:%M")
            except ValueError:
                print("日時形式が正しくありません。30分後に設定します。")
                start_time = datetime.now() + timedelta(minutes=30)
        else:
            start_time = datetime.now() + timedelta(minutes=30)
        
        # ミーティング時間の設定
        try:
            duration = int(input("ミーティング時間（分, デフォルト: 60）: ").strip() or "60")
        except ValueError:
            duration = 60
        
        # 参加者の設定
        attendees_input = input("参加者のメールアドレス（カンマ区切り, オプション）: ").strip()
        attendees = [email.strip() for email in attendees_input.split(',') if email.strip()] if attendees_input else None
        
        print(f"\nミーティングを作成中...")
        print(f"タイトル: {summary}")
        print(f"開始時刻: {start_time.strftime('%Y-%m-%d %H:%M')}")
        print(f"時間: {duration}分")
        if attendees:
            print(f"参加者: {', '.join(attendees)}")
        
        # ミーティングを作成
        meeting_info = meet_manager.create_meeting(
            summary=summary,
            description=description,
            start_time=start_time,
            duration_minutes=duration,
            attendees=attendees
        )
        
        # 結果を表示
        print("\n=== ミーティング作成完了 ===")
        print(f"ミーティングID: {meeting_info['id']}")
        print(f"タイトル: {meeting_info['summary']}")
        print(f"開始時刻: {meeting_info['start_time']}")
        print(f"終了時刻: {meeting_info['end_time']}")
        print(f"Google Meetリンク: {meeting_info['meet_link']}")
        print(f"カレンダーリンク: {meeting_info['html_link']}")
        
        # 参加リンクを強調表示
        print(f"\n📹 参加リンク:")
        print(f"   {meeting_info['join_url']}")
        
        # 詳細情報をJSONファイルに保存
        with open('meeting_info.json', 'w', encoding='utf-8') as f:
            json.dump(meeting_info, f, ensure_ascii=False, indent=2)
        print(f"\n詳細情報を 'meeting_info.json' に保存しました。")
        
    except Exception as e:
        print(f"\n❌ エラーが発生しました: {str(e)}")
        print("\n以下の点を確認してください:")
        print("1. client_secrets.json ファイルが正しく配置されているか")
        print("2. Google Cloud ConsoleでGoogle Calendar APIが有効になっているか")
        print("3. OAuth認証が正常に完了しているか")

def create_sample_meeting():
    """サンプルミーティングを作成する関数"""
    print("=== サンプルミーティング作成 ===")
    
    try:
        meet_manager = GoogleMeetManager()
        
        # サンプルミーティングを作成
        meeting_info = meet_manager.create_meeting(
            summary="サンプルミーティング",
            description="これはサンプルで作成されたミーティングです。",
            start_time=datetime.now() + timedelta(minutes=30),
            duration_minutes=60,
            attendees=None
        )
        
        print("✅ サンプルミーティングが作成されました！")
        print(f"参加リンク: {meeting_info['join_url']}")
        
        return meeting_info
        
    except Exception as e:
        print(f"❌ サンプルミーティングの作成に失敗しました: {str(e)}")
        return None

if __name__ == "__main__":
    # コマンドライン引数でサンプル実行かどうかを判定
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--sample":
        create_sample_meeting()
    else:
        main() 