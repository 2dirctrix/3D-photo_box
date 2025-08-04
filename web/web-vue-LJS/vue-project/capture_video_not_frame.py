from flask import Flask, request, jsonify, send_from_directory
import os
from datetime import datetime
from flask_cors import CORS

app = Flask(__name__, static_folder='captured_media')
CORS(app)

# 비디오 저장을 위한 디렉토리 설정
SAVE_DIR = 'captured_media'
os.makedirs(SAVE_DIR, exist_ok=True)

# 두 개의 비디오 업로드를 위한 POST API
@app.route('/upload-videos', methods=['POST'])
def upload_videos():
    # 요청에 'video1'과 'video2' 파일이 모두 있는지 확인
    if 'video1' not in request.files or 'video2' not in request.files:
        return jsonify({"status": "fail", "message": "Two video files (video1, video2) are required"}), 400

    video_file1 = request.files['video1']
    video_file2 = request.files['video2']

    # 고유한 파일명 생성을 위한 타임스탬프
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # 각 비디오 파일의 저장 경로 설정
    filename1 = f'video_{timestamp}_cam1.webm'
    filename2 = f'video_{timestamp}_cam2.webm'
    
    save_path1 = os.path.join(SAVE_DIR, filename1)
    save_path2 = os.path.join(SAVE_DIR, filename2)

    try:
        # 비디오 파일 저장
        video_file1.save(save_path1)
        video_file2.save(save_path2)

        # ----------------------------------------------------
        # 3D 재구성 모델 호출 지점
        # ----------------------------------------------------
        # 여기에 저장된 비디오 파일 경로(save_path1, save_path2)를
        # 인자로 사용하여 3D 재구성 모델을 실행하는 코드를 추가합니다.
        # 예: run_3d_reconstruction_model(save_path1, save_path2)
        # ----------------------------------------------------

    except Exception as e:
        print(f"Error saving videos: {e}")
        return jsonify({"status": "fail", "message": f"Failed to save videos: {e}"}), 500

    # 성공적으로 저장되었음을 클라이언트에 알림
    return jsonify({
        "status": "success",
        "message": "Videos uploaded successfully!",
        "paths": {
            "video1": f'{SAVE_DIR}/{filename1}',
            "video2": f'{SAVE_DIR}/{filename2}'
        }
    })

# 저장된 미디어 파일 제공을 위한 라우트
@app.route('/captured_media/<path:filename>')
def serve_media(filename):
    return send_from_directory(SAVE_DIR, filename)

# 서버 실행
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)