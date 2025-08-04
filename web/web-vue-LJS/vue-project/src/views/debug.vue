<template>
  <div class="container mt-5">
    <h2 class="text-center mb-4">🎥 3대 카메라 연결 디버깅</h2>
    <div class="row justify-content-center">
      <div class="col-md-4 text-center mb-4">
        <h5>카메라 1</h5>
        <video ref="video1" autoplay playsinline muted width="320" height="240" class="border rounded"></video>
      </div>
      <div class="col-md-4 text-center mb-4">
        <h5>카메라 2</h5>
        <video ref="video2" autoplay playsinline muted width="320" height="240" class="border rounded"></video>
      </div>
      <div class="col-md-4 text-center mb-4">
        <h5>카메라 3</h5>
        <video ref="video3" autoplay playsinline muted width="320" height="240" class="border rounded"></video>
      </div>
    </div>
    <div class="text-center mt-3">
      <button class="btn btn-primary me-2" @click="initCameras">카메라 연결 시도</button>
      <button class="btn btn-secondary" @click="testSingleCamera(2)">카메라 3 단독 테스트</button>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      stream1: null,
      stream2: null,
      stream3: null
    };
  },
  methods: {
    delay(ms) {
      return new Promise(resolve => setTimeout(resolve, ms));
    },
    stopStreams() {
      [this.stream1, this.stream2, this.stream3].forEach(stream => {
        if (stream) {
          stream.getTracks().forEach(track => track.stop());
        }
      });
      this.stream1 = this.stream2 = this.stream3 = null;
    },
    async initCameras() {
      try {
        this.stopStreams();
        console.log("🔍 장치 탐색 시작...");
        const devices = await navigator.mediaDevices.enumerateDevices();
        const videoDevices = devices.filter(d => d.kind === 'videoinput');
        console.log("🎥 감지된 비디오 장치 목록:", videoDevices);

        if (videoDevices.length < 3) {
          alert("⚠️ 세 개 이상의 웹캠이 필요합니다.");
          return;
        }

        this.stream1 = await navigator.mediaDevices.getUserMedia({
          video: { deviceId: { exact: videoDevices[0].deviceId } }
        });
        this.$refs.video1.srcObject = this.stream1;
        console.log("✅ 카메라 1 연결 성공");
        await this.delay(1000);

        this.stream2 = await navigator.mediaDevices.getUserMedia({
          video: { deviceId: { exact: videoDevices[1].deviceId } }
        });
        this.$refs.video2.srcObject = this.stream2;
        console.log("✅ 카메라 2 연결 성공");
        await this.delay(1000);

        this.stream3 = await navigator.mediaDevices.getUserMedia({
          video: { deviceId: { exact: videoDevices[2].deviceId } }
        });
        this.$refs.video3.srcObject = this.stream3;
        console.log("✅ 카메라 3 연결 성공");

      } catch (err) {
        console.error("🚨 카메라 접근 중 오류 발생");
        console.error("에러 이름:", err.name);
        console.error("에러 메시지:", err.message);
        alert("카메라 접근 실패! 콘솔 로그를 확인하세요.");
      }
    },
    async testSingleCamera(index) {
      try {
        this.stopStreams();
        const devices = await navigator.mediaDevices.enumerateDevices();
        const videoDevices = devices.filter(d => d.kind === 'videoinput');

        if (index >= videoDevices.length) {
          alert("지정한 인덱스의 카메라가 존재하지 않습니다.");
          return;
        }

        const stream = await navigator.mediaDevices.getUserMedia({
          video: { deviceId: { exact: videoDevices[index].deviceId } }
        });

        this.$refs.video1.srcObject = stream;
        this.stream1 = stream;

        console.log(`✅ 카메라 ${index + 1} 단독 연결 성공`);

      } catch (err) {
        console.error("🚨 단독 카메라 접근 중 오류 발생");
        console.error("에러 이름:", err.name);
        console.error("에러 메시지:", err.message);
        alert(`카메라 ${index + 1} 접근 실패!`);
      }
    }
  },
  beforeDestroy() {
    this.stopStreams();
  }
};
</script>

<style scoped>
video {
  background-color: black;
}
</style>
