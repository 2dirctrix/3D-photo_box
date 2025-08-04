import cv2
import os
import time

save_dir = './test_image'
os.makedirs(save_dir, exist_ok=True)

cam_index = 0
cap = cv2.VideoCapture(cam_index)

if not cap.isOpened():
    raise IOError("USB 웹캠을 열 수 없습니다.")

frame_rate = 2  # 1초에 5장
interval = 1.0 / frame_rate

max_frames = 30  # 저장할 총 장수
frame_count = 0
last_save_time = time.time()

try:
    while frame_count < max_frames:
        ret, frame = cap.read()
        if not ret:
            print("프레임 읽기 실패")
            break
        cv2.imshow('Webcam', frame)
            # 창 닫기 지원 (esc=27, q=113)
        key = cv2.waitKey(1)
        if key == 27 or key == 113:
            print('사용자에 의해 중단(q/esc)')
            stop_event.set()
            break
        now = time.time()
        if now - last_save_time >= interval:
            save_path = os.path.join(save_dir, f'frame_{frame_count:04d}.jpg')
            cv2.imwrite(save_path, frame)
            print(f"Saved: {save_path}")
            frame_count += 1
            last_save_time = now

except KeyboardInterrupt:
    print("사용자에 의해 중단되었습니다.")

cap.release()
print("총 25장 저장 완료, 프로그램을 종료합니다.")
cv2.destroyAllWindows()

