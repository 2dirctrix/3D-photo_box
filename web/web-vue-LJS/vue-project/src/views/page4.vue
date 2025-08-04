<template>
  <div class="container d-flex justify-content-center align-items-center min-vh-100">
    <div class="text-center bg-white border rounded shadow p-4" style="max-width: 500px; width: 100%;">
      <h2 class="mb-4">완성된 3D 이미지</h2>

      <!-- 안내 박스 -->
      <div class="bg-primary text-white py-5 mb-4 rounded">
        <p class="fs-5">샘플 3D 모델 파일</p>
        <p class="small">아래 버튼을 눌러 다운로드하세요</p>
      </div>

      <!-- 다운로드 버튼 -->
      <a
        href="/sample.ply"
        download="3d_model_sample.ply"
        class="btn btn-success btn-lg"
      >
        다운로드
      </a>
    </div>
  </div>
</template>
<script>
export default {
  name: "Page4"
};
// export default {
//   data() {
//     return {
//       downloadUrl: null
//     };
//   },
//   mounted() {
//     const modelId = this.$route.params.model_id;
//     this.$axios
//       .get(`/api/get-model/${modelId}/`)
//       .then((res) => {
//         this.downloadUrl = res.data.ply_url;
//       })
//       .catch((err) => {
//         console.error("모델 정보 로딩 실패:", err);
//       });
//   }
// };
</script>
