from flask import Flask
import threading
import time

app = Flask(__name__)

@app.route('/')
def index():
    return 'Openclaw 背景服務運行中'

# 背景任務範例
def background_task():
    while True:
        print('背景任務執行中...')
        time.sleep(60)

if __name__ == '__main__':
    threading.Thread(target=background_task, daemon=True).start()
    app.run(host='0.0.0.0', port=8080)
