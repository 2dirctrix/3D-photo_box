import cv2
import time
import os

# 저장 경로 설정
video_filename = 'webcam_output.avi'
photo_folder = 'photos'
frames_per_second = 5  # 1초에 5장 이미지 저장
frame_interval = 1.0 / frames_per_second

# 사진 저장 폴더 생성
if not os.path.exists(photo_folder):
    os.makedirs(photo_folder)

# 웹캠 열기
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print('웹캠을 열 수 없습니다.')
    exit()

# 해상도 및 동영상 저장 설정
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter(video_filename, fourcc, frames_per_second, (width, height))

print('웹캠 녹화 및 이미지 저장 시작. 강제 중지하려면 Ctrl+C를 누르세요.')

frame_count = 0
last_save_time = time.time()

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print('프레임 읽기 실패. 작업 종료.')
            break

        # 동영상 저장
        out.write(frame)

        # 이미지 저장 (1초에 5장)
        current_time = time.time()
        if current_time - last_save_time >= frame_interval:
            photo_filename = os.path.join(photo_folder, f'frame_{frame_count}.jpg')
            cv2.imwrite(photo_filename, frame)
            frame_count += 1
            last_save_time = current_time

        # 화면에 아무것도 띄우지 않음 (cv2.imshow, waitKey 제거)
except KeyboardInterrupt:
    print('사용자 중지 요청 감지됨. 종료합니다.')

cap.release()
out.release()
print('녹화 및 사진 저장 작업이 정상적으로 종료되었습니다.')
