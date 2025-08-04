// page3.vue

<template>
  <div class="container d-flex justify-content-center align-items-center min-vh-100">
    <div class="text-center bg-white border rounded shadow p-4" style="max-width: 500px; width: 100%;">
      <h2 class="mb-4">완성된 QR 코드</h2>

      <!-- ✅ 기본 샘플 QR -->
      <img v-if="!qrCodeUrl" src="/sampleQR.png" alt="샘플 QR" class="img-fluid mb-3" style="max-width: 300px;" />

      <!-- ✅ 실제 QR -->
      <img
        v-if="qrCodeUrl"
        :src="qrCodeUrl"
        alt="QR 코드"
        class="img-fluid mb-4"
        style="max-width: 300px;"
      />

      <!-- ✅ 다운로드 버튼 -->
      <div class="mb-3">
        <a
          v-if="qrCodeUrl"
          :href="qrCodeUrl"
          download="3d_image_qrcode.png"
          class="btn btn-success btn-lg"
        >
          QR 코드 다운로드
        </a>
      </div>

      <!-- 🔁 다시 처음으로 버튼 -->
      <div>
        <button class="btn btn-secondary" @click="goToStart">
          처음으로 돌아가기
        </button>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      qrCodeUrl: ""
    };
  },
  mounted() {
    // 예시: 실제로는 API 호출을 통해 qrCodeUrl을 가져옵니다.
    // this.$axios.get("/api/get-qr-code/").then((res) => {
    //   this.qrCodeUrl = res.data.qr_url;
    // });
    // 지금은 테스트를 위해 임시 URL을 사용합니다.
    this.qrCodeUrl = '/sampleQR.png'; // 실제 QR 코드가 있을 경우 이 줄을 API 호출로 대체
  },
  methods: {
    goToStart() {
      // this.$router.push("/");  <- 이 방식 대신 아래 방식을 사용합니다.
      
      // 페이지를 완전히 새로고침하여 / 경로로 이동합니다.
      // 이렇게 하면 page1 컴포넌트가 처음부터 다시 로드되어 모든 상태가 초기화됩니다.
      window.location.href = "/";
    }
  }
};
</script>