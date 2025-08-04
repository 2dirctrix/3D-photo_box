<template>
  <div class="container py-5 text-center">
    <h2 class="mb-4">3장의 사진을 선택하세요</h2>

    <div class="row justify-content-center">
      <div
        v-for="(img, idx) in allImages"
        :key="idx"
        class="col-6 col-md-3 mb-4"
        @click="toggleSelect(idx)"
      >
        <img :src="img" class="img-fluid rounded border" :class="{ 'border-success border-4': selectedIndexes.includes(idx) }" />
      </div>
    </div>

    <button class="btn btn-success btn-lg" @click="submitSelected" :disabled="selectedIndexes.length !== 3">
      선택한 사진 업로드 ({{ selectedIndexes.length }}/3)
    </button>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      allImages: [],
      selectedIndexes: [],
    };
  },
  mounted() {
    const saved = localStorage.getItem("capturedImages");
    if (saved) {
      this.allImages = JSON.parse(saved);
    } else {
      alert("저장된 사진이 없습니다.");
      this.$router.push('/');
    }
  },
  methods: {
    toggleSelect(idx) {
      const i = this.selectedIndexes.indexOf(idx);
      if (i === -1 && this.selectedIndexes.length < 3) {
        this.selectedIndexes.push(idx);
      } else if (i !== -1) {
        this.selectedIndexes.splice(i, 1);
      }
    },

    async submitSelected() {
      const formData = new FormData();
      this.selectedIndexes.forEach((idx, i) => {
        const base64 = this.allImages[idx];
        const blob = this.dataURLtoBlob(base64);
        formData.append(`image${i + 1}`, blob, `selected_${i + 1}.jpg`);
      });

      try {
        const res = await axios.post("http://localhost:5000/select-photo", formData);
        console.log("✅ 업로드 성공:", res.data);
        this.$router.push("/page2_3d");
      } catch (err) {
        alert("서버 업로드 실패");
        console.error(err);
      }
    },

    dataURLtoBlob(dataURL) {
      const byteString = atob(dataURL.split(',')[1]);
      const mimeString = dataURL.split(',')[0].split(':')[1].split(';')[0];
      const ab = new ArrayBuffer(byteString.length);
      const ia = new Uint8Array(ab);
      for (let i = 0; i < byteString.length; i++) {
        ia[i] = byteString.charCodeAt(i);
      }
      return new Blob([ab], { type: mimeString });
    }
  }
};
</script>

<style scoped>
.border-success {
  border-width: 4px !important;
}
</style>
