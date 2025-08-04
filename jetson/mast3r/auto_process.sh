#!/bin/bash
WATCH_DIR="/home/andymion/mast3r/test_image"
RESULT_GLB="/home/andymion/mast3r/output_model/result.glb"
REMOTE_USER="jet"
REMOTE_HOST="192.168.100.249"
REMOTE_DIR="/home/jet/Desktop/results"

# sshpass 설치 필요: sudo apt-get install sshpass

count_files() {
    ls -1 "$WATCH_DIR"/*.jpg 2>/dev/null | wc -l
}

while true; do
    count=$(count_files)
    if [ "$count" -ge 30 ]; then
        echo "25 이상의 사진 감지됨: $count 장"
        # infer 단계: MASt3R SfM 파이썬 파이프라인 호출
        python /home/andymion/mast3r/run_mast3r_sfm.py \
          --input_dir "$WATCH_DIR" \
          --output_dir "/home/andymion/mast3r/output_model" \
          --model_name "/home/andymion/mast3r/checkpoints/MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric.pth" \
          --image_size 288

        echo "run_mast3r_sfm.py 끝! 이제 result.glb 감지 시작"

        last_mtime=0
        sent_glb=false
        while true; do
            if [ -f "$RESULT_GLB" ]; then
                mtime=$(stat -c %Y "$RESULT_GLB")
                if [ "$mtime" -ne "$last_mtime" ]; then
                    echo "result.glb가 새로 갱신됨 (mtime: $mtime)"
                    sshpass -p " " scp "$RESULT_GLB" ${REMOTE_USER}@${REMOTE_HOST}:${REMOTE_DIR}/
                    if [ $? -eq 0 ]; then
                        echo "파일 전송 완료. test_image 폴더 내 이미지 파일 삭제 시작..."
                        rm -f "$WATCH_DIR"/*.jpg
                        rm -rf "/home/andymion/mast3r/output_model/cache"
                        #rm -f "$RESULT_GLB"
                        echo "images 삭제 완료. 다음 감지 대기로 돌아감."
                        last_mtime=$mtime
                        sent_glb=true
                        break
                    else
                        echo "파일 전송 실패"
                    fi
                fi
            else
                echo "result.glb 없음, 대기 중..."
            fi
            sleep 5
        done
    fi
    sleep 5
done

