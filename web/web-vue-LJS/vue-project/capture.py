from flask import Flask, request, jsonify, send_from_directory, url_for
from werkzeug.utils import secure_filename
import os
from datetime import datetime
from flask_cors import CORS

# 앱 초기화
app = Flask(__name__, static_folder='captured_images')
CORS(app)  # CORS 허용

# 최대 업로드 용량 제한 (예: 20MB)
app.config['MAX_CONTENT_LENGTH'] = 20 * 1024 * 1024  # 20MB

# 사진 저장 디렉토리 설정
SAVE_DIR = 'captured_images'
os.makedirs(SAVE_DIR, exist_ok=True)



@app.route('/select-photo', methods=['POST'])
def upload_selected_photos():
    uploaded_files = request.files
    if len(uploaded_files) != 3:
        return jsonify({
            "status": "fail",
            "message": f"3장의 이미지가 필요합니다. 현재 {len(uploaded_files)}장 업로드됨."
        }), 400

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    saved_paths = {}

    try:
        for idx in range(1, 4):
            key = f'image{idx}'
            if key not in uploaded_files:
                return jsonify({
                    "status": "fail",
                    "message": f"Missing image: {key}"
                }), 400

            image = uploaded_files[key]
            filename = secure_filename(f'selected_{timestamp}_{idx}.jpg')
            save_path = os.path.join(SAVE_DIR, filename)
            image.save(save_path)

            # 저장된 이미지 경로 반환
            image_url = url_for('serve_image', filename=filename, _external=True)
            saved_paths[key] = image_url

    except Exception as e:
        return jsonify({
            "status": "fail",
            "message": f"이미지 저장 실패: {str(e)}"
        }), 500

    return jsonify({
        "status": "success",
        "message": "선택한 사진이 성공적으로 저장되었습니다.",
        "paths": saved_paths
    })


# ✅ 이미지 파일 제공 라우트
@app.route('/captured_images/<path:filename>')
def serve_image(filename):
    return send_from_directory(SAVE_DIR, filename)

# ✅ 서버 실행
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
