#!/bin/bash
WATCH_DIR="/home/andymion/photos"
RESULT_PLY="/home/andymion/InstantSplat/assets/sora/sanghor/sparse_4/0/points3D.ply"
REMOTE_USER="jet"
REMOTE_HOST="192.168.100.249"
REMOTE_DIR="/home/jet/Desktop/results"

# sshpass 설치 필요: sudo apt-get install sshpass

count_files() {
    ls -1 "$WATCH_DIR"/*.jpg 2>/dev/null | wc -l
}

while true; do
    count=$(count_files)
    if [ "$count" -ge 100 ]; then
        echo "100장 이상의 사진 감지됨: $count 장"
        bash /home/andymion/InstantSplat/scripts/run_infer.sh "$WATCH_DIR"
        echo "run_infer.sh 끝! 이제 points3D.ply 감지 시작"

        last_mtime=0
        sent_ply=false
        while true; do
            if [ -f "$RESULT_PLY" ]; then
                mtime=$(stat -c %Y "$RESULT_PLY")
                if [ "$mtime" -ne "$last_mtime" ]; then
                    echo "points3D.ply가 새로 갱신됨 (mtime: $mtime)"
                    sshpass -p " " scp "$RESULT_PLY" ${REMOTE_USER}@${REMOTE_HOST}:${REMOTE_DIR}/
                    if [ $? -eq 0 ]; then
                        echo "파일 전송 완료. photos 폴더 이미지 파일 삭제 시작..."
                        rm -f "$WATCH_DIR"/*.jpg
                        echo "images 삭제 완료. 다음 100장 감지 대기로 돌아감."
                        last_mtime=$mtime
                        sent_ply=true
                        break  # 바깥 while로 나가서 다시 감지 시작
                    else
                        echo "파일 전송 실패"
                    fi
                fi
            else
                echo "points3D.ply 없음, 대기 중..."
            fi
            sleep 5
        done
    fi
    sleep 5
done

