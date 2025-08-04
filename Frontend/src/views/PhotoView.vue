<template>
  <div class="min-h-screen bg-gradient-to-br from-pink-50 via-purple-50 to-indigo-50 relative overflow-hidden">
    <!-- 배경 장식 요소들 -->
    <div class="absolute inset-0 overflow-hidden pointer-events-none">
      <div class="absolute top-10 left-10 text-pink-200 animate-float">
        <Sparkles class="w-8 h-8" />
      </div>
      <div class="absolute top-1/4 right-16 text-purple-200 animate-float delay-300">
        <Heart class="w-6 h-6" />
      </div>
      <div class="absolute bottom-1/4 left-16 text-indigo-200 animate-float delay-500">
        <Star class="w-7 h-7" />
      </div>
      <div class="absolute bottom-10 right-10 text-pink-200 animate-float delay-700">
        <Sparkles class="w-5 h-5" />
      </div>
      <div class="absolute top-1/2 left-8 text-purple-200 animate-float delay-1000">
        <Camera class="w-6 h-6" />
      </div>
      <div class="absolute top-16 right-1/4 text-pink-200 animate-float delay-1200">
        <Heart class="w-5 h-5" />
      </div>
    </div>

    <!-- 메인 콘텐츠 -->
    <div class="relative z-10 min-h-screen px-4 py-8 sm:px-6 lg:px-8">
      <div class="flex justify-center">
        <PhotoViewer
          v-if="fileUrls && fileUrls.length === 5" 
          :photos="fileUrls" 
        />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import axios from 'axios'
import axiosInstance from '@/plugins/axios'
import PhotoViewer from '@/components/PhotoViewer.vue'
import { Camera, Heart, Sparkles, Star } from 'lucide-vue-next'

const route = useRoute()
const router = useRouter()
const uuid = route.params.uuid

const fileUrls = ref(null)

onMounted(async () => {
  try {
    const res = await axiosInstance.get(`/file/${uuid}`)
    // const res = await axios.get(`http://localhost:3000/api/v0/file/${uuid}`)
    console.log(res.data);
    fileUrls.value = res.data.fileUrls;
  } catch (err) {
    console.error('모델 정보 로드 실패 :', err)
    router.push('/404')
  }
})
</script>

<style scoped>
:not(:defined)>* {
  display: none;
}
</style>