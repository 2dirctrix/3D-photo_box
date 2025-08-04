<template>
  <div class="container text-center py-5">
    <h2 class="mb-4">사진 자동 촬영</h2>

    <div class="mb-4">
      <button class="btn btn-primary btn-lg" @click="startCapture" :disabled="isCapturing">
        {{ isCapturing ? `촬영 중... (${capturedImages.length}/4)` : '사진 자동 촬영 시작' }}
      </button>
    </div>

    <div class="row">
      <div v-for="(image, index) in previewImages" :key="index" class="col-6 col-md-3 mb-3">
        <img :src="image" class="img-fluid rounded" />
      </div>
    </div>

    <div class="position-relative d-inline-block mt-4">
      <video ref="video" autoplay playsinline muted width="640" height="480" class="rounded border"></video>
      <div v-if="countdown > 0" class="countdown-overlay">{{ countdown }}</div>
    </div>

    <canvas ref="canvas" width="640" height="480" style="display: none;"></canvas>
  </div>
</template>

<script>
export default {
  data() {
    return {
      capturedImages: [],
      previewImages: [],
      isCapturing: false,
      countdown: 0,
    };
  },
  mounted() {
    navigator.mediaDevices.getUserMedia({ video: true })
      .then(stream => this.$refs.video.srcObject = stream)
      .catch(err => {
        alert("카메라 접근에 실패했습니다.");
        console.error(err);
      });
  },
  methods: {
    async startCapture() {
      if (this.isCapturing) return;
      this.capturedImages = [];
      this.previewImages = [];
      this.isCapturing = true;

      for (let i = 0; i < 4; i++) {
        await this.runCountdown();
        await this.capturePhoto();
      }

      // base64로 localStorage에 저장
      localStorage.setItem("capturedImages", JSON.stringify(this.previewImages));
      this.isCapturing = false;
      this.$router.push('/page2_pick');
    },

    runCountdown() {
      return new Promise(resolve => {
        this.countdown = 3;
        const interval = setInterval(() => {
          this.countdown--;
          if (this.countdown === 0) {
            clearInterval(interval);
            setTimeout(resolve, 500);
          }
        }, 1000);
      });
    },

    capturePhoto() {
      return new Promise(resolve => {
        const video = this.$refs.video;
        const canvas = this.$refs.canvas;
        const ctx = canvas.getContext('2d');
        ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
        const base64 = canvas.toDataURL('image/jpeg');
        this.previewImages.push(base64);
        resolve();
      });
    }
  }
};
</script>

<style scoped>
.countdown-overlay {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  font-size: 120px;
  color: red;
  font-weight: bold;
  text-shadow: 3px 3px 10px rgba(0, 0, 0, 0.7);
  pointer-events: none;
}
</style>
