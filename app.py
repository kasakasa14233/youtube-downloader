from flask import Flask, render_template, request, send_from_directory
import yt_dlp
import os
import shutil

# Flaskアプリの初期化
app = Flask(__name__)

# ダウンロードした一時ファイルを保存する場所
DOWNLOAD_FOLDER = "temp_downloads"

# 1. 最初のページを表示するルート
@app.route('/')
def index():
    # templates/index.html というファイルを表示する
    return render_template('index.html')

# 2. "ダウンロード"ボタンが押された時の処理を行うルート
@app.route('/download', methods=['POST'])
def download():
    # Webサイトの入力欄からURLを取得
    youtube_url = request.form['url']
    
    if not youtube_url:
        return "URLが入力されていません。"

    # 一時保存フォルダをクリーンアップ
    if os.path.exists(DOWNLOAD_FOLDER):
        shutil.rmtree(DOWNLOAD_FOLDER)
    os.makedirs(DOWNLOAD_FOLDER)

    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': os.path.join(DOWNLOAD_FOLDER, '%(title)s.%(ext)s'),
        'postprocessors': [{'key': 'FFmpegVideoConvertor', 'preferedformat': 'mp4'}],
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(youtube_url, download=True)
            # ダウンロードされたファイル名を取得
            filename = ydl.prepare_filename(info)
            # 拡張子を.mp4に修正
            base, _ = os.path.splitext(filename)
            final_filename = os.path.basename(base + ".mp4")

        # ダウンロードしたファイルをユーザーに送信する
        return send_from_directory(DOWNLOAD_FOLDER, final_filename, as_attachment=True)
    
    except Exception as e:
        return f"ダウンロード中にエラーが発生しました: {e}"

# ===== このプログラムを直接実行したときに、Webサーバーを起動する =====
# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=5001, debug=True)

