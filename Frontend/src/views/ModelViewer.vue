<template>
  <div class="model-viewer-page">

    <model-viewer ref="viewer" :src="fileUrl" ar ar-scale="fixed" camera-controls touch-action="pan-y" alt="3D Model"
      shadow-intensity="2" :skybox-image="skyboxImage" skybox-height="2m" max-camera-orbit="auto 90deg auto"
      xr-environment></model-viewer>

    <div class="controls">
      <a v-if="fileUrl" class="btn btn-primary" :href="fileUrl" download>
        DOWNLOAD
      </a>

      <!-- 배경 변경 버튼들 -->
      <button class="btn btn-secondary" @click="skyboxImage = defaultSkybox">
        RESET BG
      </button>

      <button class="btn btn-secondary" @click="skyboxImage = moonImage">
        CHANGE BG 2
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import axios from 'axios'

import spruitSunriseHDR from '@/assets/spruit_sunrise_1k_HDR.jpg'
import moon from '@/assets/moon.jpg'

const route = useRoute()
const uuid = route.params.uuid

const fileUrl = ref('')
const defaultSkybox = spruitSunriseHDR
const skyboxImage = ref(defaultSkybox)

const moonImage = moon;

onMounted(async () => {
  try {
    const res = await axios.get(`https://lookback.my-lab.blog/api/v0/file/${uuid}`)
    console.log(res.data);
    fileUrl.value = res.data.fileUrl
  } catch (err) {
    console.error('모델 정보 로드 실패 :', err)
  }
})
</script>

<style scoped>
:not(:defined)>* {
  display: none;
}

.model-viewer-page {
  display: flex;
  flex-direction: column;
  align-items: center;
}

model-viewer {
  width: 100vw;
  height: 90vh;
}

.controls {
  margin: 1rem 0;
  display: flex;
  gap: 0.5rem;
}
</style>