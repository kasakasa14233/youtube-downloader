import yt_dlp
import os

# --- ここから設定 ---

# ダウンロードしたいYoutube動画のURLをここに貼り付け
YOUTUBE_URL="https://www.youtube.com/watch?v=Ph9-aHYgUcI"

# 保存先のフォルダ名
SAVE_DIR = "downloads"

# --- 設定はここまで ---


def download_video_as_mp4(url, save_path):
    """
    yt-dlpを使ってYouTube動画をMP4形式でダウンロードする関数
    """
    if not os.path.exists(save_path):
        os.makedirs(save_path)
        print(f"保存先フォルダ '{save_path}' を作成しました。")

    # yt-dlpのダウンロード設定
    ydl_opts = {
        # --- ここがMP4を指定する重要な部分 ---
        # 1. ダウンロードするフォーマットを選択
        #    'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'
        #    上記の意味：
        #    - 最高のMP4映像と、最高のM4A音声（MP4と相性が良い）をダウンロードして結合
        #    - それが無理なら、次に良いMP4（映像＋音声）をダウンロード
        #    - それも無理なら、利用可能な最高のものをダウンロード
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        
        # 2. ダウンロード後に必ずMP4コンテナに再格納する設定
        'postprocessors': [{
            'key': 'FFmpegVideoConvertor',
            'preferedformat': 'mp4',
        }],
        
        # 保存先のパスとファイル名のテンプレート
        'outtmpl': os.path.join(save_path, '%(title)s.%(ext)s'),
    }

    print(f"\nダウンロードを開始します...（MP4形式指定）")
    print(f"URL: {url}")
    print(f"保存先: {save_path}")
    print("-------------------------------------------")

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        
        print("-------------------------------------------")
        print("🎉 ダウンロードが正常に完了しました！")

    except Exception as e:
        print("\nエラー：ダウンロード中に問題が発生しました。")
        print(f"エラー内容: {e}")


# ===== メインの実行部分 =====
if __name__ == '__main__':
    if "ここにダウンロードしたい" in YOUTUBE_URL:
        print("エラー：プログラムを編集して、ダウンロードしたい動画のURLを設定してください。")
    else:
        download_video_as_mp4(YOUTUBE_URL, SAVE_DIR)#
