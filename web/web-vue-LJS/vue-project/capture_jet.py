from flask import Flask, request, jsonify, send_from_directory, Response
import os
import cv2
from datetime import datetime
from flask_cors import CORS
import time  # 재연결 시 잠시 대기용

app = Flask(__name__, static_folder='captured_images')
CORS(app, resources={r"/*": {"origins": "*"}})  # CORS: Vue에서 접근 허용

# 🟢 스트리밍용 카메라 객체 (MJPEG)
camera = cv2.VideoCapture(0)

def reopen_camera():
    global camera
    if camera.isOpened():
        camera.release()
    time.sleep(0.5)  # 잠시 대기 후 재연결 시도
    camera = cv2.VideoCapture(0)

# MJPEG 스트리밍 제너레이터
def gen_frames():
    global camera
    while True:
        success, frame = camera.read()
        if not success:
            # 카메라 재연결 시도
            reopen_camera()
            success, frame = camera.read()
            if not success:
                # 재연결 실패 시 잠시 대기 후 재시도 또는 스트림 종료
                time.sleep(1)
                continue
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

# MJPEG 영상 스트리밍 (Vue에서 <img>로 표시)
@app.route('/video_feed')
def video_feed():
    return Response(gen_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

# 📸 사진 촬영 및 저장 요청 처리
@app.route('/take-photo', methods=['POST'])
def take_photo():
    global camera
    print("📸 take_photo 요청 수신됨")

    success, frame = camera.read()
    if not success:
        reopen_camera()
        success, frame = camera.read()
        if not success:
            return jsonify({"status": "fail", "message": "카메라 캡처 실패"}), 500

    save_dir = 'captured_images'
    os.makedirs(save_dir, exist_ok=True)

    # 파일명에 마이크로초 포함해 중복 방지
    filename = f'photo_{datetime.now().strftime("%Y%m%d_%H%M%S_%f")}.jpg'
    save_path = os.path.join(save_dir, filename)

    cv2.imwrite(save_path, frame)

    return jsonify({
        "status": "success",
        "message": "사진 저장 완료",
        "path": f'captured_images/{filename}'
    })

# 저장된 이미지 파일 제공 (Vue에서 미리보기용으로 사용)
@app.route('/captured_images/<path:filename>')
def serve_image(filename):
    return send_from_directory('captured_images', filename)

# 서버 실행
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
