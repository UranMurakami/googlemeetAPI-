from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from auth import GoogleMeetAuth
from config import CALENDAR_ID

class GoogleMeetManager:
    """Google Meetミーティングを管理するクラス"""
    
    def __init__(self):
        self.auth = GoogleMeetAuth()
        self.service = None
    
    def _get_service(self):
        """認証済みのサービスを取得"""
        if not self.service:
            self.service = self.auth.get_service()
        return self.service
    
    def create_meeting(self, 
                      summary: str,
                      description: str = "",
                      start_time: Optional[datetime] = None,
                      duration_minutes: int = 60,
                      attendees: Optional[list] = None,
                      timezone: str = "Asia/Tokyo") -> Dict[str, Any]:
        """
        Google Meetミーティングを作成
        
        Args:
            summary: ミーティングのタイトル
            description: ミーティングの説明
            start_time: 開始時刻（Noneの場合は現在時刻から30分後）
            duration_minutes: ミーティングの長さ（分）
            attendees: 参加者のメールアドレスリスト
            timezone: タイムゾーン
            
        Returns:
            作成されたミーティングの情報
        """
        service = self._get_service()
        
        # 開始時刻が指定されていない場合は30分後
        if start_time is None:
            start_time = datetime.now() + timedelta(minutes=30)
        
        # 終了時刻を計算
        end_time = start_time + timedelta(minutes=duration_minutes)
        
        # イベントの作成
        event = {
            'summary': summary,
            'description': description,
            'start': {
                'dateTime': start_time.isoformat(),
                'timeZone': timezone,
            },
            'end': {
                'dateTime': end_time.isoformat(),
                'timeZone': timezone,
            },
            'attendees': [{'email': email} for email in (attendees or [])],
            'conferenceData': {
                'createRequest': {
                    'requestId': f"meet-{datetime.now().strftime('%Y%m%d-%H%M%S')}",
                    'conferenceSolutionKey': {
                        'type': 'hangoutsMeet'
                    }
                }
            }
        }
        
        try:
            # カレンダーにイベントを挿入
            event = service.events().insert(
                calendarId=CALENDAR_ID,
                body=event,
                conferenceDataVersion=1
            ).execute()
            
            # ミーティング情報を抽出
            meeting_info = {
                'id': event['id'],
                'summary': event['summary'],
                'description': event.get('description', ''),
                'start_time': event['start']['dateTime'],
                'end_time': event['end']['dateTime'],
                'meet_link': event['conferenceData']['entryPoints'][0]['uri'],
                'join_url': event['conferenceData']['entryPoints'][0]['uri'],
                'conference_id': event['conferenceData']['conferenceId'],
                'html_link': event['htmlLink']
            }
            
            return meeting_info
            
        except Exception as e:
            raise Exception(f"ミーティングの作成に失敗しました: {str(e)}")
    
    def get_meeting_info(self, event_id: str) -> Dict[str, Any]:
        """
        既存のミーティング情報を取得
        
        Args:
            event_id: イベントID
            
        Returns:
            ミーティング情報
        """
        service = self._get_service()
        
        try:
            event = service.events().get(
                calendarId=CALENDAR_ID,
                eventId=event_id
            ).execute()
            
            if 'conferenceData' in event:
                meeting_info = {
                    'id': event['id'],
                    'summary': event['summary'],
                    'description': event.get('description', ''),
                    'start_time': event['start']['dateTime'],
                    'end_time': event['end']['dateTime'],
                    'meet_link': event['conferenceData']['entryPoints'][0]['uri'],
                    'join_url': event['conferenceData']['entryPoints'][0]['uri'],
                    'conference_id': event['conferenceData']['conferenceId'],
                    'html_link': event['htmlLink']
                }
                return meeting_info
            else:
                raise Exception("このイベントにはGoogle Meetリンクが含まれていません")
                
        except Exception as e:
            raise Exception(f"ミーティング情報の取得に失敗しました: {str(e)}")
    
    def update_meeting(self, event_id: str, **kwargs) -> Dict[str, Any]:
        """
        ミーティング情報を更新
        
        Args:
            event_id: イベントID
            **kwargs: 更新する項目（summary, description, start_time, end_time, attendees）
            
        Returns:
            更新されたミーティング情報
        """
        service = self._get_service()
        
        try:
            # 現在のイベントを取得
            event = service.events().get(
                calendarId=CALENDAR_ID,
                eventId=event_id
            ).execute()
            
            # 更新項目を適用
            if 'summary' in kwargs:
                event['summary'] = kwargs['summary']
            if 'description' in kwargs:
                event['description'] = kwargs['description']
            if 'start_time' in kwargs:
                event['start']['dateTime'] = kwargs['start_time'].isoformat()
            if 'end_time' in kwargs:
                event['end']['dateTime'] = kwargs['end_time'].isoformat()
            if 'attendees' in kwargs:
                event['attendees'] = [{'email': email} for email in kwargs['attendees']]
            
            # イベントを更新
            updated_event = service.events().update(
                calendarId=CALENDAR_ID,
                eventId=event_id,
                body=event
            ).execute()
            
            return self.get_meeting_info(event_id)
            
        except Exception as e:
            raise Exception(f"ミーティングの更新に失敗しました: {str(e)}")
    
    def delete_meeting(self, event_id: str) -> bool:
        """
        ミーティングを削除
        
        Args:
            event_id: イベントID
            
        Returns:
            削除成功時はTrue
        """
        service = self._get_service()
        
        try:
            service.events().delete(
                calendarId=CALENDAR_ID,
                eventId=event_id
            ).execute()
            return True
            
        except Exception as e:
            raise Exception(f"ミーティングの削除に失敗しました: {str(e)}") 