#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Google Meet API使用例
"""

from datetime import datetime, timedelta
from meet_manager import GoogleMeetManager
import json

def example_create_meeting():
    """ミーティング作成の例"""
    print("=== ミーティング作成例 ===")
    
    meet_manager = GoogleMeetManager()
    
    # 基本的なミーティング作成
    meeting_info = meet_manager.create_meeting(
        summary="週次チーム会議",
        description="今週の進捗確認と来週の計画について話し合います。",
        start_time=datetime.now() + timedelta(hours=1),
        duration_minutes=60,
        attendees=["team1@example.com", "team2@example.com"]
    )
    
    print(f"✅ ミーティングが作成されました！")
    print(f"タイトル: {meeting_info['summary']}")
    print(f"参加リンク: {meeting_info['join_url']}")
    
    return meeting_info

def example_get_meeting_info(event_id):
    """ミーティング情報取得の例"""
    print(f"\n=== ミーティング情報取得例 (ID: {event_id}) ===")
    
    meet_manager = GoogleMeetManager()
    
    try:
        meeting_info = meet_manager.get_meeting_info(event_id)
        print(f"タイトル: {meeting_info['summary']}")
        print(f"開始時刻: {meeting_info['start_time']}")
        print(f"参加リンク: {meeting_info['join_url']}")
        return meeting_info
    except Exception as e:
        print(f"❌ エラー: {str(e)}")
        return None

def example_update_meeting(event_id):
    """ミーティング更新の例"""
    print(f"\n=== ミーティング更新例 (ID: {event_id}) ===")
    
    meet_manager = GoogleMeetManager()
    
    try:
        # ミーティングを30分後に変更
        new_start_time = datetime.now() + timedelta(minutes=30)
        
        updated_info = meet_manager.update_meeting(
            event_id,
            summary="更新された週次チーム会議",
            description="更新された説明文です。",
            start_time=new_start_time
        )
        
        print(f"✅ ミーティングが更新されました！")
        print(f"新しいタイトル: {updated_info['summary']}")
        print(f"新しい開始時刻: {updated_info['start_time']}")
        return updated_info
    except Exception as e:
        print(f"❌ エラー: {str(e)}")
        return None

def example_delete_meeting(event_id):
    """ミーティング削除の例"""
    print(f"\n=== ミーティング削除例 (ID: {event_id}) ===")
    
    meet_manager = GoogleMeetManager()
    
    try:
        success = meet_manager.delete_meeting(event_id)
        if success:
            print(f"✅ ミーティングが削除されました！")
        return success
    except Exception as e:
        print(f"❌ エラー: {str(e)}")
        return False

def example_batch_create_meetings():
    """複数ミーティング作成の例"""
    print("\n=== 複数ミーティング作成例 ===")
    
    meet_manager = GoogleMeetManager()
    meetings = []
    
    # 今週の毎日のミーティングを作成
    for i in range(5):  # 月曜日から金曜日
        start_time = datetime.now() + timedelta(days=i+1, hours=9)  # 翌日から毎日9時
        
        meeting_info = meet_manager.create_meeting(
            summary=f"デイリースタンドアップ {i+1}",
            description=f"毎日の進捗確認ミーティング",
            start_time=start_time,
            duration_minutes=30,
            attendees=["team@example.com"]
        )
        
        meetings.append(meeting_info)
        print(f"✅ {meeting_info['summary']} を作成しました")
    
    return meetings

def main():
    """メイン実行関数"""
    print("Google Meet API 使用例")
    print("=" * 50)
    
    try:
        # 1. ミーティング作成
        meeting_info = example_create_meeting()
        
        if meeting_info:
            event_id = meeting_info['id']
            
            # 2. ミーティング情報取得
            example_get_meeting_info(event_id)
            
            # 3. ミーティング更新
            example_update_meeting(event_id)
            
            # 4. 更新後の情報確認
            example_get_meeting_info(event_id)
            
            # 5. ミーティング削除
            example_delete_meeting(event_id)
        
        # 6. 複数ミーティング作成（コメントアウト）
        # meetings = example_batch_create_meetings()
        # print(f"\n{len(meetings)}個のミーティングを作成しました")
        
    except Exception as e:
        print(f"❌ エラーが発生しました: {str(e)}")

if __name__ == "__main__":
    main() 