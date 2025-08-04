<template>
  <div class="d-flex justify-content-center align-items-center min-vh-100 bg-light">
    <div class="text-center p-4 border rounded shadow bg-white align-items-center" style="max-width: 500px; width: 100%;">
      <h2 class="mb-4">3D 이미지 촬영 (Jetson 카메라)</h2>

      <!-- 실시간 Jetson 스트림 -->
      <img
        :src="jetsonStreamUrl"
        alt="Jetson Camera Stream"
        class="img-fluid border rounded mb-3"
        style="width: 100%; max-height: 240px;"
        v-if="!imagePreview"
      />

      <!-- 촬영된 이미지 미리보기 -->
      <div v-if="imagePreview" class="mb-3">
        <img :src="imagePreview" alt="촬영된 이미지" class="img-fluid rounded" />
      </div>

      <!-- 촬영 버튼 -->
      <div>
        <button
          v-if="!counting"
          @click="startCountdown"
          class="btn btn-primary btn-lg mb-3"
        >
          카운트 다운 시작
        </button>
      </div>

      <!-- 카운트다운 표시 -->
      <div v-if="counting" class="fs-1 fw-bold text-danger">
        {{ countdown }}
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
      imagePreview: null,
      jetsonStreamUrl: 'http://192.168.100.249:5000/video_feed' // Jetson IP로 수정!
    };
  },
  methods: {
    startCountdown() {
      this.countdown = 3;
      this.counting = true;
      const interval = setInterval(() => {
        if (this.countdown === 0) {
          clearInterval(interval);
          this.capturePhoto();
        } else {
          this.countdown--;
        }
      }, 1000);
    },
    async capturePhoto() {
      try {
        const res = await axios.post('http://192.168.100.249:5000/take-photo');
        if (res.data.status === "success") {
          const imageUrl = 'http://192.168.100.249:5000/' + res.data.path;
          this.imagePreview = imageUrl;

          // 잠시 보여준 뒤 page2로 이동 (선택)
          setTimeout(() => {
            this.$router.push("/page2");
          }, 1000);
        } else {
          alert("촬영 실패: " + res.data.message);
        }
      } catch (error) {
        alert("Jetson과 통신 실패");
        console.error(error);
      }
    }
  }
};
</script>
