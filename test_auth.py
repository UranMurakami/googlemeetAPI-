#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
認証テストスクリプト
"""

from auth import GoogleMeetAuth
import json

def test_authentication():
    """認証テストを実行"""
    print("=== Google Meet API 認証テスト ===")
    
    try:
        # Google Meet Authを初期化
        auth = GoogleMeetAuth()
        
        print("認証を開始しています...")
        print("ブラウザが開いてGoogleアカウントでの認証が求められます。")
        
        # 認証を実行
        service = auth.authenticate()
        
        print("✅ 認証が成功しました！")
        
        # カレンダー情報を取得してテスト
        calendar = service.calendars().get(calendarId='primary').execute()
        print(f"カレンダー名: {calendar.get('summary', 'プライマリカレンダー')}")
        print(f"カレンダーID: {calendar.get('id')}")
        
        # トークン情報を確認
        if auth.creds:
            print(f"アクセストークン: {'有効' if auth.creds.valid else '無効'}")
            print(f"トークン期限: {auth.creds.expiry}")
            print(f"リフレッシュトークン: {'あり' if auth.creds.refresh_token else 'なし'}")
        
        return True
        
    except Exception as e:
        print(f"❌ 認証エラー: {str(e)}")
        return False

def check_token_file():
    """トークンファイルの存在を確認"""
    import os
    
    if os.path.exists('token.json'):
        print("✅ token.json ファイルが存在します")
        try:
            with open('token.json', 'r') as f:
                token_data = json.load(f)
            print(f"トークン情報: {list(token_data.keys())}")
            return True
        except Exception as e:
            print(f"❌ トークンファイルの読み込みエラー: {str(e)}")
            return False
    else:
        print("❌ token.json ファイルが存在しません")
        return False

if __name__ == "__main__":
    print("認証状態を確認しています...")
    
    # トークンファイルの確認
    token_exists = check_token_file()
    
    if not token_exists:
        print("\n認証を実行します...")
        test_authentication()
    else:
        print("\n既存のトークンで認証をテストします...")
        test_authentication() 