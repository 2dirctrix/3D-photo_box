<template>
  <div class="w-full max-w-6xl mx-auto space-y-8">
    <!-- 사진 갤러리 -->
    <div class="relative">
      <!-- 배경 장식 -->
      <div class="absolute -top-4 -left-4 text-pink-300 animate-float">
        <Sparkles class="w-6 h-6" />
      </div>
      <div class="absolute -top-2 -right-6 text-purple-300 animate-float delay-300">
        <Heart class="w-5 h-5" />
      </div>

      <!-- 데스크톱 레이아웃 -->
      <div class="hidden md:flex gap-6 items-start">
        <!-- 왼쪽: 4장의 작은 사진들 (2x2 그리드) -->
        <div class="flex-1 max-w-md">
          <div class="bg-white/90 backdrop-blur-sm p-6 rounded-3xl shadow-2xl border-2 border-white/50">
            <div class="grid grid-cols-2 gap-4">
              <div 
                v-for="(photo, index) in smallPhotos" 
                :key="photo.id" 
                class="relative group"
              >
                <div class="absolute -inset-0.5 bg-gradient-to-r from-pink-500 via-purple-500 to-indigo-500 rounded-2xl blur opacity-50 group-hover:opacity-75 transition-opacity"></div>
                <div class="relative bg-white p-2 rounded-xl shadow-lg">
                  <img
                    :src="photo"
                    class="w-full h-48 object-cover rounded-lg"
                  />
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 오른쪽: 1장의 큰 사진 -->
        <div class="flex-1 max-w-md">
          <div class="bg-white/90 backdrop-blur-sm p-6 rounded-3xl shadow-2xl border-2 border-white/50">
            <div class="relative group">
              <div class="absolute -inset-1 bg-gradient-to-r from-indigo-500 via-purple-500 to-pink-500 rounded-2xl blur opacity-60 group-hover:opacity-80 transition-opacity"></div>
              <div class="relative bg-white p-3 rounded-xl shadow-xl">
                <img
                  :src="mainPhoto"
                  class="w-full h-96 object-cover rounded-lg"
                />
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 모바일 레이아웃 -->
      <div class="md:hidden space-y-6">
        <!-- 위쪽: 1장의 큰 사진 -->
        <div class="bg-white/90 backdrop-blur-sm p-4 rounded-3xl shadow-2xl border-2 border-white/50">
          <div class="relative group">
            <div class="absolute -inset-1 bg-gradient-to-r from-indigo-500 via-purple-500 to-pink-500 rounded-2xl blur opacity-60 group-hover:opacity-80 transition-opacity"></div>
            <div class="relative bg-white p-3 rounded-xl shadow-xl">
              <img
                :src="mainPhoto"
                class="w-full h-64 object-cover rounded-lg"
              />
            </div>
          </div>
        </div>

        <!-- 아래쪽: 4장의 작은 사진들 (2x2 그리드) -->
        <div class="bg-white/90 backdrop-blur-sm p-4 rounded-3xl shadow-2xl border-2 border-white/50">
          <div class="grid grid-cols-2 gap-3">
            <div 
              v-for="(photo, index) in smallPhotos" 
              :key="photo.id" 
              class="relative group"
            >
              <div class="absolute -inset-0.5 bg-gradient-to-r from-pink-500 via-purple-500 to-indigo-500 rounded-2xl blur opacity-50 group-hover:opacity-75 transition-opacity"></div>
              <div class="relative bg-white p-2 rounded-xl shadow-lg">
                <img
                  :src="photo"
                  class="w-full h-32 object-cover rounded-lg"
                />
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 액션 버튼들 -->
    <div class="flex flex-col sm:flex-row gap-4 justify-center items-center">
      <button 
        @click="handleDownload"
        class="bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 text-white px-8 py-6 rounded-2xl shadow-xl transform transition-transform hover:scale-105 flex items-center space-x-3"
      >
        <Download class="w-5 h-5" />
        <span class="text-lg font-bold">모든 사진 다운로드</span>
      </button>
    </div>

    <!-- 하단 메시지 -->
    <div class="text-center space-y-4">
      <div class="bg-gradient-to-r from-purple-100 to-pink-100 rounded-2xl p-6 border border-purple-200">
        <p class="text-sm text-purple-600">
          📅 사진은 3일간 다운로드 가능하며, 이후 자동 삭제됩니다
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { Download, Heart, Sparkles } from 'lucide-vue-next'

const props = defineProps({
  photos: {
    type: Array,
    required: true
  }
})

// 4장의 작은 사진과 1장의 큰 사진
const smallPhotos = computed(() => props.photos.slice(1, 5))
const mainPhoto = computed(() => props.photos[0])

console.log(smallPhotos);
console.log(mainPhoto);

const handleDownload = () => {
  // 실제 구현에서는 ZIP 파일 다운로드 로직
  console.log('사진 다운로드 시작')
}
</script>