import cv2
import threading
import os
import time
import paramiko

SSH_HOST = '192.168.100.112'
SSH_USER = 'andymion'
SSH_PASS = ' '  # 비밀번호 입력
REMOTE_PHOTO_DIR = '/home/andymion/mast3r/test_image/'

SAVE_FOLDER = './photos'
os.makedirs(SAVE_FOLDER, exist_ok=True)
FRAMES_PER_SECOND = 5
FRAME_INTERVAL = 1.0 / FRAMES_PER_SECOND
TARGET_COUNT = 30

image_count = 0
count_lock = threading.Lock()
stop_event = threading.Event()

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

def webcam_capture_and_send():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print('웹캠 열기 실패')
        return

    last_save_time = time.time()
    local_photo_count = 0
    try:
        while not stop_event.is_set() and local_photo_count < TARGET_COUNT:
            ret, frame = cap.read()
            if not ret:
                print('프레임 읽기 실패')
                break
            cv2.imshow('Webcam', frame)
            key = cv2.waitKey(1)
            if key == 27 or key == 113:
                print('사용자에 의해 중단(q/esc)')
                stop_event.set()
                break
            curr_time = time.time()
            if curr_time - last_save_time >= FRAME_INTERVAL:
                photo_path = os.path.join(SAVE_FOLDER, f'{local_photo_count:04d}.jpg')
                cv2.imwrite(photo_path, frame)
                remote_path = f"{REMOTE_PHOTO_DIR}{local_photo_count:04d}.jpg"
                threading.Thread(target=upload_file, args=(photo_path, remote_path)).start()
                local_photo_count += 1
                last_save_time = curr_time
    except KeyboardInterrupt:
        print('중단 신호 수신...')
    cap.release()

if __name__ == '__main__':
    print('단일 웹캠에서 30장 저장/전송 시작 (Ctrl+C로 중단 가능)')
    th = threading.Thread(target=webcam_capture_and_send)
    th.start()
    th.join()
    print("전체 작업이 정상 종료되었습니다.")
    cv2.destroyAllWindows()

