<template>
  <div class="file">
    <h1>업로드</h1>
    <input type="file" @change="onFileChange" multiple /> 
    <button @click="uploadFile" :disabled="!selectedFiles.length">
      업로드
    </button>
    <div v-if="selectedFiles.length">
      <h3>선택된 파일:</h3>
      <ul>
        <li v-for="file in selectedFiles" :key="file.name">{{ file.name }}</li>
      </ul>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import axiosInstance from '@/plugins/axios';
import { useRouter } from 'vue-router';

// 여러 파일을 담을 배열로 변경
const selectedFiles = ref([]); 

const onFileChange = (event) => {
  // 선택된 모든 파일 가져오기
  const files = event.target.files; 
  if (files.length) {
    // FileList를 배열로 변환하고, 첫 5개 파일만 슬라이스하여 저장
    selectedFiles.value = Array.from(files).slice(0, 5); 
  } else {
    selectedFiles.value = [];
  }
};

const router = useRouter();

const uploadFile = async () => {
  if (!selectedFiles.value.length) return;

  const formData = new FormData();
  // 선택된 파일들을 반복하여 FormData에 각각 추가
  selectedFiles.value.forEach(file => { 
    // 백엔드에서 여러 파일을 받을 수 있도록 'myFiles'와 같이 복수형 이름을 사용합니다.
    formData.append('files', file); 
  });

  try {
    const response = await axiosInstance.post(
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
.file {
  padding: 20px;
  border: 1px solid #eee;
  border-radius: 8px;
  max-width: 400px;
  margin: 50px auto;
  text-align: center;
}
h1 {
  color: #333;
  margin-bottom: 20px;
}
input[type="file"] {
  margin-bottom: 15px;
  display: block;
  width: 100%;
}
button {
  background-color: #007bff;
  color: white;
  padding: 10px 20px;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 16px;
}
button:disabled {
  background-color: #cccccc;
  cursor: not-allowed;
}
ul {
  list-style: none;
  padding: 0;
  text-align: left;
  margin-top: 15px;
  border-top: 1px solid #eee;
  padding-top: 10px;
}
li {
  padding: 5px 0;
  border-bottom: 1px dotted #eee;
}
li:last-child {
  border-bottom: none;
}
</style>