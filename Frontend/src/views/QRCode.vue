<template>
  <div class="qr-code-view">
    <h2>파일 공유용 QR 코드</h2>
    <canvas ref="canvas"></canvas>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import { useRoute } from 'vue-router';
import QRCode from 'qrcode';

const route = useRoute()

const canvas = ref(null);

// const BASE_URL = import.meta.env.BASE_URL; // 또는 process.env.VUE_APP_FRONTEND_BASE_URL
const BASE_URL = 'https://lookback.my-lab.blog';

onMounted(() => {
  // 컴포넌트가 마운트된 후 QR 코드 생성
  generateQrCode();
});

watch(() => route.params.uuid, () => {
  generateQrCode();
});

// QR 코드 생성 로직 함수로 분리
const generateQrCode = () => {
  if (canvas.value && route.params.uuid) {
    // const qrContent = `http://192.168.100.157:5173/file/${route.params.uuid}`;
    const qrContent = `${BASE_URL}/file/${route.params.uuid}`;

    QRCode.toCanvas(canvas.value, qrContent, {
      width: 200,
      margin: 2
    })
      .catch(err => console.error('QR 생성 에러 :', err));
  } else if (canvas.value) {
    const context = canvas.value.getContext('2d');

    if (context) {
      context.clearRect(0, 0, canvas.value.width, canvas.value.height);
    }
  }
};
</script>

<style scoped>
.qr-code-view {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 1rem;
}

canvas {
  border: 1px solid #ddd;
}
</style>