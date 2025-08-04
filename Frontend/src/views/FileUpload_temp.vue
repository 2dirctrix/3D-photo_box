<template>
  <div class="file">
    <h1>업로드</h1>
    <input type="file" @change="onFileChange" />
    <button @click="uploadFile" :disabled="!selectedFile">
      업로드
    </button>
  </div>
</template>

<script setup>
import { ref } from 'vue';
// import axios from 'axios';
import axiosInstance from '@/plugins/axios';
import { useRouter } from 'vue-router';

const selectedFile = ref(null);

const onFileChange = (event) => {
  const file = event.target.files[0];
  if (file) {
    selectedFile.value = file;
  }
};

const router = useRouter();

const uploadFile = async () => {
  if (!selectedFile.value) return;

  const formData = new FormData();
  formData.append('myFile', selectedFile.value);

  try {
    const response = await axiosInstance.post(
      // const response = await axios.post(
      // 'https://lookback.my-lab.blog/api/v0/file/upload',
      '/file/upload',
      formData,
      {
        headers: {
          'Content-Type': 'multipart/form-data'
        },
        onUploadProgress: progressEvent => {
          const percent = Math.round(
            (progressEvent.loaded * 100) / progressEvent.total
          );
          console.log(`업로드 ${percent}% 진행...`);
        }
      }
    );
    console.log('업로드 완료 : ', response.data);

    try {
      const { uuid } = response.data;
      router.push({ name: 'qrcode', params: { uuid } });
    } catch (error) {
      console.error(error);
    }
  } catch (error) {
    console.error('업로드 실패 : ', error);
  }
};
</script>

<style scoped>
h3 {
  margin: 40px 0 0;
}

ul {
  list-style-type: none;
  padding: 0;
}

li {
  display: inline-block;
  margin: 0 10px;
}

a {
  color: #42b983;
}
</style>