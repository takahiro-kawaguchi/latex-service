import os
import subprocess
from flask import Flask, request, send_file, render_template_string

app = Flask(__name__)

# 保存先フォルダの作成
UPLOAD_FOLDER = 'uploads'
OUTPUT_FOLDER = 'outputs'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# HTMLテンプレート（簡易版）
HTML_PAGE = '''
<!doctype html>
<title>PDF Crop Service</title>
<h1>PDFをアップロードして余白をカット</h1>
<form method=post enctype=multipart/form-data>
  <input type=file name=file>
  <input type=submit value=Upload&Crop>
</form>
'''

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        if 'file' not in request.files:
            return "ファイルがありません"
        
        file = request.files['file']
        if file.filename == '':
            return "ファイルが選択されていません"

        if file and file.filename.endswith('.pdf'):
            input_path = os.path.join(UPLOAD_FOLDER, file.filename)
            output_filename = f"cropped_{file.filename}"
            output_path = os.path.join(OUTPUT_FOLDER, output_filename)
            
            # 1. ファイルを保存
            file.save(input_path)

            try:
                # 2. pdfcropコマンドの実行
                # shell=False はセキュリティ上の推奨設定です
                subprocess.run(['pdfcrop', input_path, output_path], check=True)
                
                # 3. 処理済みファイルを返す
                return send_file(output_path, as_attachment=True)
            
            except subprocess.CalledProcessError as e:
                return f"PDFの処理中にエラーが発生しました: {e}"
            finally:
                # 必要に応じて、処理後にファイルを削除するロジックをここに追加
                pass

    return HTML_PAGE

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)