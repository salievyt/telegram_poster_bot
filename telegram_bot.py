import os
import requests


class TelegramBot:
    def __init__(self):
        self.token = os.environ.get('TELEGRAM_BOT_TOKEN')
        self.channel_id = os.environ.get('TELEGRAM_CHANNEL_ID')
        self.base_url = f"https://api.telegram.org/bot{self.token}"
    
    def send_video_notification(self, video_title, video_url, description=""):
        if not self.token or not self.channel_id:
            return {
                'success': False,
                'error': 'Токен бота или ID канала не настроены'
            }
        
        message = self._format_message(video_title, video_url, description)
        
        try:
            url = f"{self.base_url}/sendMessage"
            payload = {
                "chat_id": self.channel_id,
                "text": message,
                "parse_mode": "HTML",
                "disable_web_page_preview": False
            }
            
            response = requests.post(url, json=payload, timeout=10)
            result = response.json()
            
            if result.get('ok'):
                return {
                    'success': True,
                    'message': 'Уведомление успешно отправлено!'
                }
            else:
                return {
                    'success': False,
                    'error': result.get('description', 'Неизвестная ошибка')
                }
        
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': f'Ошибка при отправке: {str(e)}'
            }
    
    def _format_message(self, title, url, description):
        message = f"🎬 <b>Новое видео!</b>\n\n"
        message += f"📹 <b>{title}</b>\n\n"
        
        if description:
            message += f"{description}\n\n"
        
        message += f"🔗 <a href='{url}'>Смотреть видео</a>"
        
        return message
    
    def test_connection(self):
        if not self.token:
            return {
                'success': False,
                'error': 'Токен бота не настроен'
            }
        
        try:
            url = f"{self.base_url}/getMe"
            response = requests.get(url, timeout=10)
            result = response.json()
            
            if result.get('ok'):
                bot_info = result.get('result', {})
                return {
                    'success': True,
                    'bot_name': bot_info.get('first_name', 'Unknown'),
                    'bot_username': bot_info.get('username', 'Unknown')
                }
            else:
                return {
                    'success': False,
                    'error': result.get('description', 'Неизвестная ошибка')
                }
        
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': f'Ошибка подключения: {str(e)}'
            }
