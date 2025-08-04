from flask import Flask, request, jsonify, send_from_directory
import os
import cv2
from datetime import datetime
from flask_cors import CORS

app = Flask(__name__, static_folder='captured_media')
CORS(app)

# 모든 캡처된 미디어를 저장할 최상위 디렉토리
SAVE_DIR = 'captured_media'
os.makedirs(SAVE_DIR, exist_ok=True)

@app.route('/upload-videos', methods=['POST'])
def upload_videos():
    if 'video1' not in request.files or 'video2' not in request.files:
        return jsonify({"status": "fail", "message": "Two video files (video1, video2) are required"}), 400

    video_file1 = request.files['video1']
    video_file2 = request.files['video2']

    # --- 1. 하나의 세션 폴더를 생성하여 모든 프레임을 통합 관리 ---
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    session_folder_name = f'session_{timestamp}'
    session_path = os.path.join(SAVE_DIR, session_folder_name)
    os.makedirs(session_path, exist_ok=True)
    
    # 원본 비디오 파일명 (폴더가 고유하므로 파일명은 간단하게)
    video_filename1 = 'video_cam1.webm'
    video_filename2 = 'video_cam2.webm'
    
    save_path1 = os.path.join(session_path, video_filename1)
    save_path2 = os.path.join(session_path, video_filename2)

    try:
        # 원본 비디오 파일 저장
        video_file1.save(save_path1)
        video_file2.save(save_path2)

        # --- 2. 프레임 추출 함수에 공통 폴더와 카메라 접두사 전달 ---
        # 이제 모든 프레임은 'session_path' 한 곳에 저장됩니다.
        extract_frames(save_path1, session_path, 'cam1')
        extract_frames(save_path2, session_path, 'cam2')

        # 이곳에서 3D 재구성 로직을 시작할 수 있습니다.
        # 예: run_stereo_reconstruction(session_path)

    except Exception as e:
        print(f"Error processing videos: {e}")
        return jsonify({"status": "fail", "message": f"Failed to process videos: {e}"}), 500

    return jsonify({
        "status": "success",
        "message": "Videos uploaded and all frames extracted into a single folder.",
        "session_folder": session_folder_name,
        "video_paths": {
            "video1": os.path.join(session_folder_name, video_filename1),
            "video2": os.path.join(session_folder_name, video_filename2)
        }
    })

def extract_frames(video_path, output_folder, camera_prefix):
    """
    비디오 파일에서 프레임을 추출하여 이미지 파일로 저장합니다.
    Args:
        video_path (str): 비디오 파일 경로
        output_folder (str): 프레임을 저장할 공통 폴더 경로
        camera_prefix (str): 프레임 파일명 앞에 붙일 접두사 (예: 'cam1')
    """
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Error: Cannot open video file {video_path}")
        return

    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # --- 3. 파일명에 접두사를 추가하여 카메라 구분 및 충돌 방지 ---
        frame_filename = os.path.join(output_folder, f"{camera_prefix}_frame_{frame_count:05d}.jpg")
        cv2.imwrite(frame_filename, frame)
        frame_count += 1
        
    cap.release()
    print(f"Extracted {frame_count} frames from {video_path} using prefix '{camera_prefix}'")

# 저장된 미디어 제공을 위한 라우트 (변경 없음)
# send_from_directory는 하위 폴더 경로도 잘 처리합니다.
@app.route('/captured_media/<path:filename>')
def serve_media(filename):
    return send_from_directory(app.config['STATIC_FOLDER'], filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)