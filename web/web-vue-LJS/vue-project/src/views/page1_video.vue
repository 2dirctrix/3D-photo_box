<template>
  <div class="d-flex justify-content-center align-items-center min-vh-100 bg-light">
    <div class="text-center p-4 border rounded shadow bg-white" style="width: 80%; max-width: 900px;">
      <h2 class="mb-4">3D 이미지 처리를 위한<br />3초 영상 동시 촬영</h2>
      
      <!-- 비디오 화면 영역 -->
      <div class="d-flex justify-content-around mb-3">
        <!-- 카메라 1 -->
        <div class="me-2">
          <video
            ref="video1"
            autoplay
            playsinline
            muted
            class="img-fluid rounded border"
            width="320"
            height="240"
            v-show="!recordedVideoUrl1"
          ></video>
          <video v-if="recordedVideoUrl1" :src="recordedVideoUrl1" controls class="img-fluid rounded"></video>
        </div>
        
        <!-- 카메라 2 -->
        <div class="ms-2">
          <video
            ref="video2"
            autoplay
            playsinline
            muted
            class="img-fluid rounded border"
            width="320"
            height="240"
            v-show="!recordedVideoUrl2"
          ></video>
          <video v-if="recordedVideoUrl2" :src="recordedVideoUrl2" controls class="img-fluid rounded"></video>
        </div>
        <!-- 카메라 3 -->
        <div class="ms-2">
          <video
            ref="video3"
            autoplay
            playsinline
            muted
            class="img-fluid rounded border"
            width="320"
            height="240"
            v-show="!recordedVideoUrl3"
          ></video>
          <video v-if="recordedVideoUrl3" :src="recordedVideoUrl3" controls class="img-fluid rounded"></video>
        </div>
      </div>

      <!-- 컨트롤 버튼 영역 -->
      <div>
        <!-- 촬영 시작 버튼 -->
        <button
          v-if="!counting && !isRecording && !recordedVideoUrl1"
          @click="startCountdown"
          class="btn btn-primary btn-lg mb-3"
          :disabled="!camerasReady"
        >
          {{ camerasReady ? '촬영 시작' : '카메라 준비 중...' }}
        </button>

        <!-- 재촬영 및 전송 버튼 -->
        <div v-if="recordedVideoUrl1">
          <p class="mt-2">이 영상으로 진행하시겠습니까?</p>
          <button @click="uploadVideos" class="btn btn-success btn-lg me-2">
            업로드 및 다음 단계
          </button>
          <button @click="reset" class="btn btn-secondary btn-lg">
            다시 촬영
          </button>
        </div>
      </div>

      <!-- 상태 표시 영역 -->
      <div v-if="counting || isRecording" class="fs-1 fw-bold text-danger">
        <span v-if="counting">{{ countdown }}</span>
        <span v-if="isRecording">◉ 녹화 중...</span>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  data() {
    return {
      countdown: 3,
      counting: false,
      isRecording: false,
      camerasReady: false,
      
      // 카메라 1 관련 데이터
      stream1: null,
      mediaRecorder1: null,
      recordedChunks1: [],
      recordedVideoUrl1: null,

      // 카메라 2 관련 데이터
      stream2: null,
      mediaRecorder2: null,
      recordedChunks2: [],
      recordedVideoUrl2: null,

      // 카메라 3 관련 데이터
      stream3: null,
      mediaRecorder3: null,
      recordedChunks3: [],
      recordedVideoUrl3: null,
    };
  },
  mounted() {
    this.initCameras();
  },
  beforeDestroy() {
    if (this.stream1) this.stream1.getTracks().forEach(track => track.stop());
    if (this.stream2) this.stream2.getTracks().forEach(track => track.stop());
    if (this.stream3) this.stream3.getTracks().forEach(track => track.stop());
  },
  methods: {
    async initCameras() {
      try {
        const devices = await navigator.mediaDevices.enumerateDevices();
        const videoDevices = devices.filter(device => device.kind === 'videoinput');

        if (videoDevices.length < 3) {
          alert("세 개 이상의 카메라가 필요합니다.");
          return;
        }

        // 각 카메라에 대한 스트림을 병렬로 요청
        [this.stream1, this.stream2,this.stream3] = await Promise.all([
          navigator.mediaDevices.getUserMedia({ video: { deviceId: { exact: videoDevices[0].deviceId } } }),
          navigator.mediaDevices.getUserMedia({ video: { deviceId: { exact: videoDevices[1].deviceId } } }),
          navigator.mediaDevices.getUserMedia({ video: { deviceId: { exact: videoDevices[2].deviceId } } })
        ]);

        this.$refs.video1.srcObject = this.stream1;
        this.$refs.video2.srcObject = this.stream2;
        this.$refs.video3.srcObject = this.stream3;
        this.camerasReady = true;

      } catch (err) {
        alert("카메라 접근에 실패했습니다. 권한을 확인해주세요.");
        console.error(err);
      }
    },
    startCountdown() {
      this.reset(); // 재촬영 시 초기화
      this.countdown = 3;
      this.counting = true;
      const interval = setInterval(() => {
        this.countdown--;
        if (this.countdown === 0) {
          clearInterval(interval);
          this.counting = false;
          this.startRecording();
        }
      }, 1000);
    },
    startRecording() {
      if (!this.stream1 || !this.stream2 || !this.stream3) return;
      this.isRecording = true;

      // 두 카메라에 대한 MediaRecorder 설정 및 시작
      this.mediaRecorder1 = this.createRecorder(this.stream1, '1');
      this.mediaRecorder2 = this.createRecorder(this.stream2, '2');
      this.mediaRecorder3 = this.createRecorder(this.stream3, '3');

      this.mediaRecorder1.start();
      this.mediaRecorder2.start();
      this.mediaRecorder3.start();

      // 3초 후 두 녹화 동시 중지
      setTimeout(() => {
        if (this.mediaRecorder1 && this.mediaRecorder1.state === 'recording') this.mediaRecorder1.stop();
        if (this.mediaRecorder2 && this.mediaRecorder2.state === 'recording') this.mediaRecorder2.stop();
        if (this.mediaRecorder3 && this.mediaRecorder3.state === 'recording') this.mediaRecorder3.stop();
        this.isRecording = false;
      }, 3000);
    },
    // MediaRecorder 생성 헬퍼 함수
    createRecorder(stream, id) {
      const recordedChunks = [];
      const options = { mimeType: 'video/webm; codecs=vp9' };
      const mediaRecorder = new MediaRecorder(stream, options);

      mediaRecorder.ondataavailable = (event) => {
        if (event.data.size > 0) recordedChunks.push(event.data);
      };

      mediaRecorder.onstop = () => {
        const videoBlob = new Blob(recordedChunks, { type: 'video/webm' });
        const videoUrl = URL.createObjectURL(videoBlob);
        if (id === '1') {
          this.recordedVideoUrl1 = videoUrl;
          this.recordedChunks1 = recordedChunks; // 업로드를 위해 저장
        } else if (id === '2'){
          this.recordedVideoUrl2 = videoUrl;
          this.recordedChunks2 = recordedChunks; // 업로드를 위해 저장
        } else {
          this.recordedVideoUrl3 = videoUrl;
          this.recordedChunks3 = recordedChunks; // 업로드를 위해 저장
        }
      };
      
      return mediaRecorder;
    },
    async uploadVideos() {
      if (!this.recordedVideoUrl1 || !this.recordedVideoUrl2 || !this.recordedVideoUrl3) return;

      const formData = new FormData();
      
      const blob1 = new Blob(this.recordedChunks1, { type: 'video/webm' });
      const blob2 = new Blob(this.recordedChunks2, { type: 'video/webm' });
      const blob3 = new Blob(this.recordedChunks3, { type: 'video/webm' });

      formData.append("video1", blob1, "capture1.webm");
      formData.append("video2", blob2, "capture2.webm");
      formData.append("video3", blob3, "capture3.webm");

      try {
        console.log("세 개의 비디오 업로드를 시작합니다...");
        await axios.post('http://localhost:5000/upload-videos', formData);
        
        alert('비디오 업로드 성공!');
        this.$router.push("/page1_photo");
      } catch (error) {
        alert('업로드에 실패했습니다.');
        console.error(error);
      }
    },
    reset() {
      this.recordedVideoUrl1 = null;
      this.recordedVideoUrl2 = null;
      this.recordedVideoUrl3 = null;

      this.recordedChunks1 = [];
      this.recordedChunks2 = [];
      this.recordedChunks3 = [];

      this.isRecording = false;
      this.counting = false;
    }
  }
};
</script>

<style scoped>
@keyframes blink {
  50% { opacity: 0; }
}
.text-danger span {
  animation: blink 1s linear infinite;
}
</style>
