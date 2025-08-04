import cv2
import threading
import os
import time
import paramiko
import numpy as np
import pyrealsense2 as rs

# SSH 접속 정보
SSH_HOST = '192.168.100.112'
SSH_USER = 'andymion'
SSH_PASS = ' '  # 비밀번호 입력
REMOTE_PHOTO_DIR = '/home/andymion/photos/'

photo_folder = 'photos'
os.makedirs(photo_folder, exist_ok=True)
frames_per_second = 5
frame_interval = 1.0 / frames_per_second

# 전역 카운트 및 락/이벤트
image_count = 0
count_lock = threading.Lock()
stop_event = threading.Event()
TARGET_COUNT = 100

def increment_and_check():
    global image_count
    with count_lock:
        image_count += 1
        if image_count >= TARGET_COUNT:
            stop_event.set()
            print(f"{TARGET_COUNT}장이 전송되어 모든 작업을 종료합니다.")

def upload_file(local_path, remote_path):
    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(SSH_HOST, username=SSH_USER, password=SSH_PASS)
        sftp = ssh.open_sftp()
        try:
            sftp.mkdir(REMOTE_PHOTO_DIR)
        except:
            pass
        sftp.put(local_path, remote_path)
        sftp.close()
        ssh.close()
        print(f"전송 성공: {local_path} ➟ {remote_path}")
        increment_and_check()
    except Exception as e:
        print(f"전송 실패: {local_path} → {remote_path}, 원인: {e}")

def cam_thread(cam_idx, video_filename, file_num_start, file_num_step):
    cap = cv2.VideoCapture(cam_idx)
    if not cap.isOpened():
        print(f'카메라{cam_idx} 열기 실패')
        return
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    out = cv2.VideoWriter(video_filename, fourcc, 30, (width, height))
    local_photo_count = 0
    last_save_time = time.time()
    try:
        while not stop_event.is_set():
            ret, frame = cap.read()
            if not ret:
                print(f'카메라{cam_idx} 프레임 읽기 실패')
                break
            out.write(frame)
            curr_time = time.time()
            if curr_time - last_save_time >= frame_interval:
                num = file_num_start + file_num_step * local_photo_count
                photo_path = os.path.join(photo_folder, f'{num}.jpg')
                cv2.imwrite(photo_path, frame)
                remote_path = f"{REMOTE_PHOTO_DIR}{num}.jpg"
                threading.Thread(target=upload_file, args=(photo_path, remote_path)).start()
                local_photo_count += 1
                last_save_time = curr_time
    except KeyboardInterrupt:
        print(f'카메라{cam_idx} 중단')
    cap.release()
    out.release()

def realsense_thread(serial, video_filename, file_num_start, file_num_step):
    pipeline = rs.pipeline()
    config = rs.config()
    if serial:
        config.enable_device(serial)
    config.enable_stream(rs.stream.color, 640, 480, rs.format.bgr8, 30)
    pipeline.start(config)
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    out = None
    local_photo_count = 0
    last_save_time = time.time()
    try:
        while not stop_event.is_set():
            frames = pipeline.wait_for_frames()
            color_frame = frames.get_color_frame()
            if not color_frame:
                continue
            frame = np.asanyarray(color_frame.get_data())
            if out is None:
                height, width, _ = frame.shape
                out = cv2.VideoWriter(video_filename, fourcc, 30, (width, height))
            out.write(frame)
            curr_time = time.time()
            if curr_time - last_save_time >= frame_interval:
                num = file_num_start + file_num_step * local_photo_count
                photo_path = os.path.join(photo_folder, f'{num}.jpg')
                cv2.imwrite(photo_path, frame)
                remote_path = f"{REMOTE_PHOTO_DIR}{num}.jpg"
                threading.Thread(target=upload_file, args=(photo_path, remote_path)).start()
                local_photo_count += 1
                last_save_time = curr_time
    except KeyboardInterrupt:
        print('리얼센스 중단')
    finally:
        pipeline.stop()
        if out:
            out.release()

REALSENSE_SERIAL = '233722071819'

threads = [
    threading.Thread(target=cam_thread, args=(2, 'cam0.avi', 0, 3)),
    threading.Thread(target=cam_thread, args=(6, 'cam1.avi', 1, 3)),
    threading.Thread(target=realsense_thread, args=(REALSENSE_SERIAL, 'realsense.avi', 2, 3)),
]
for t in threads:
    t.daemon = True
    t.start()

print('웹캠2대+리얼센스1대 녹화/사진저장/전송 동시작동(Ctrl+C 또는 100장 전송 시 종료)')

for t in threads:
    t.join()
print("전체 작업이 정상 종료되었습니다.")
