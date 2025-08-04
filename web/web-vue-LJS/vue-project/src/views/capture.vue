<template>
  <button @click="capturePhoto">사진 촬영 요청</button>
</template>

<script setup>
import axios from 'axios'

async function capturePhoto() {
  try {
    const res = await axios.get('http://localhost:5000/take-photo')
    alert(res.data.message)
  } catch (error) {
    alert('촬영 요청 실패')
    console.error(error)
  }
}
</script>
