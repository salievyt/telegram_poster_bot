import os
from flask import Flask, render_template, request, jsonify
from telegram_bot import TelegramBot

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

bot = TelegramBot()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/test', methods=['GET'])
def test_bot():
    result = bot.test_connection()
    return jsonify(result)


@app.route('/api/send', methods=['POST'])
def send_notification():
    data = request.get_json(silent=True)
    
    if data is None:
        return jsonify({
            'success': False,
            'error': 'Неверный формат данных. Ожидается JSON.'
        }), 400
    
    try:
        video_title = data.get('title', '').strip()
        video_url = data.get('url', '').strip()
        description = data.get('description', '').strip()
    except AttributeError:
        return jsonify({
            'success': False,
            'error': 'Неверный формат данных'
        }), 400
    
    if not video_title:
        return jsonify({
            'success': False,
            'error': 'Название видео обязательно'
        }), 400
    
    if not video_url:
        return jsonify({
            'success': False,
            'error': 'Ссылка на видео обязательна'
        }), 400
    
    result = bot.send_video_notification(video_title, video_url, description)
    
    if result['success']:
        return jsonify(result)
    else:
        return jsonify(result), 400


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
