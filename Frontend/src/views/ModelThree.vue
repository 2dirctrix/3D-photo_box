<template>
  <div class="model-viewer-page">
    <canvas ref="canvas" class="webgl-canvas"></canvas>

    <div class="controls">
      <a v-if="fileUrl" class="btn btn-primary" :href="fileUrl" download>
        DOWNLOAD
      </a>

      <button class="btn btn-secondary" @click="changeSkybox(defaultSkybox)">
        RESET BG
      </button>

      <button class="btn btn-secondary" @click="changeSkybox(moonImage)">
        CHANGE BG 2
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, watch } from 'vue';
import { useRoute, useRouter } from 'vue-router';
// import axios from 'axios';
import axiosInstance from '@/plugins/axios';


import * as THREE from 'three';
// import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { PLYLoader } from 'three/examples/jsm/loaders/PLYLoader.js';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
// import { RGBELoader } from 'three/examples/jsm/loaders/RGBELoader.js';

import { TextureLoader } from 'three/src/loaders/TextureLoader.js';

// 에셋 이미지 임포트
import spruitSunriseHDR from '@/assets/spruit_sunrise_1k_HDR.jpg';
import moon from '@/assets/moon.jpg';

const route = useRoute();
const router = useRouter();
const uuid = route.params.uuid;

const fileUrl = ref('');
const defaultSkybox = spruitSunriseHDR;
const skyboxImage = ref(defaultSkybox);
const moonImage = moon;

// Three.js 관련 변수들
const canvas = ref(null);
let scene, camera, renderer, controls, model;

// Three.js 초기화 함수
const initThree = () => {
  // 씬 생성
  scene = new THREE.Scene();

  // 카메라 생성
  camera = new THREE.PerspectiveCamera(
    75,
    window.innerWidth / window.innerHeight,
    0.1,
    1000
  );
  camera.position.set(0, 1, 3);

  // 렌더러 생성
  renderer = new THREE.WebGLRenderer({
    canvas: canvas.value,
    antialias: true,
    alpha: true
  });
  renderer.setSize(window.innerWidth, window.innerHeight * 0.9);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  renderer.outputEncoding = THREE.sRGBEncoding;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1;

  // 궤도 컨트롤러 추가
  controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.dampingFactor = 0.05;
  controls.maxPolarAngle = Math.PI / 2;

  // 환경맵/스카이박스 로드 (초기 배경 설정)
  loadSkybox(defaultSkybox);

  // 윈도우 크기 변경 시 렌더러 및 카메라 업데이트
  window.addEventListener('resize', onWindowResize);
};

// PLY 모델 로드 함수
const loadModel = (url) => {
  if (model) {
    scene.remove(model);
    model.traverse((object) => {
      if (object.isMesh) {
        if (object.geometry) object.geometry.dispose();
        if (object.material) {
          if (Array.isArray(object.material)) {
            object.material.forEach(material => material.dispose());
          } else {
            object.material.dispose();
          }
        }
      }
    });
  }

  const loader = new PLYLoader();
  loader.load(
    url,
    (plyGeometry) => {
      const material = new THREE.MeshBasicMaterial({ vertexColors: true });

      model = new THREE.Mesh(plyGeometry, material);
      // PLY 모델의 크기가 클 수 있으니 스케일 조정 (필요에 따라)
      model.scale.set(0.1, 0.1, 0.1);
      scene.add(model);

      // 모델을 카메라에 맞게 조정 (간단한 예시)
      const box = new THREE.Box3().setFromObject(model);
      const center = box.getCenter(new THREE.Vector3());
      const size = box.getSize(new THREE.Vector3());
      const maxDim = Math.max(size.x, size.y, size.z);
      const fov = camera.fov * (Math.PI / 180);
      let cameraZ = Math.abs(maxDim / 2 / Math.tan(fov / 2));
      cameraZ *= 1.5;
      // 모델 중앙 상단에서 바라보도록
      camera.position.set(center.x, center.y + size.y * 0.5, center.z + cameraZ);
      camera.lookAt(center);
      controls.target.copy(center);
      controls.update();
    },
    undefined,
    (error) => {
      console.error('3D 모델 로드 실패:', error);
      router.push('/404');
    }
  );
};

// GLF 3D 모델 로드 함수
// const loadModel = (url) => {
//   if (model) {
//     scene.remove(model); // 기존 모델이 있으면 제거
//     model.traverse((object) => {
//       if (object.isMesh) {
//         if (object.geometry) object.geometry.dispose();
//         if (object.material) {
//           if (Array.isArray(object.material)) {
//             object.material.forEach(material => material.dispose());
//           } else {
//             object.material.dispose();
//           }
//         }
//       }
//     });
//   }

//   const loader = new GLTFLoader();
//   loader.load(
//     url,
//     (gltf) => {
//       model = gltf.scene;
//       model.scale.set(1, 1, 1); // 모델 스케일 조정 (필요에 따라)
//       scene.add(model);

//       // 모델을 카메라에 맞게 조정 (간단한 예시)
//       const box = new THREE.Box3().setFromObject(model);
//       const center = box.getCenter(new THREE.Vector3());
//       const size = box.getSize(new THREE.Vector3());
//       const maxDim = Math.max(size.x, size.y, size.z);
//       const fov = camera.fov * (Math.PI / 180);
//       let cameraZ = Math.abs(maxDim / 2 / Math.tan(fov / 2));
//       cameraZ *= 1.5; // 약간의 여백
//       camera.position.set(center.x, center.y + size.y * 0.5, center.z + cameraZ); // 모델 중앙 상단에서 바라보도록
//       camera.lookAt(center);
//       controls.target.copy(center); // 컨트롤러 타겟도 모델 중앙으로
//       controls.update();
//     },
//     undefined,
//     (error) => {
//       console.error('3D 모델 로드 실패:', error);
//     }
//   );
// };

// 스카이박스/환경맵 변경 함수
const loadSkybox = (imageUrl) => {
  if (!imageUrl) return;

  // 일반 JPG/PNG 파일을 로드할 때는 TextureLoader를 사용합니다.
  const loader = new TextureLoader();

  loader.load(
    imageUrl,
    (texture) => {
      texture.mapping = THREE.EquirectangularReflectionMapping;
      texture.encoding = THREE.sRGBEncoding;

      scene.background = texture;
      scene.environment = texture;

      // 환경맵이 업데이트되면 렌더러의 톤 매핑 노출을 업데이트할 수 있습니다 (필요시).
      // renderer.toneMappingExposure = 1.0;
    },
    undefined,
    (error) => {
      console.error('스카이박스 로드 실패 :', error);
      scene.background = null;
      scene.environment = null;
    }
  );
};

// 배경 변경 버튼 클릭 핸들러
const changeSkybox = (imagePath) => {
  skyboxImage.value = imagePath;
  loadSkybox(imagePath);
};

// 렌더링 루프
const animate = () => {
  if (controls) {
    requestAnimationFrame(animate);
    controls.update();
    renderer.render(scene, camera);
  }
};

// 윈도우 크기 변경 핸들러
const onWindowResize = () => {
  camera.aspect = window.innerWidth / (window.innerHeight * 0.9);
  camera.updateProjectionMatrix();
  renderer.setSize(window.innerWidth, window.innerHeight * 0.9);
};

// 컴포넌트 마운트 시
onMounted(async () => {
  initThree();
  animate();

  try {
    const res = await axiosInstance.get(`/file/${uuid}`);
    // const res = await axios.get(`https://lookback.my-lab.blog/api/v0/file/${uuid}`);
    console.log(res.data);
    fileUrl.value = res.data.fileUrl;

    if (fileUrl.value) {
      loadModel(fileUrl.value);
    }
  } catch (err) {
    console.error('모델 정보 로드 실패 :', err);
    router.push('/404');
  }
});

// 컴포넌트 언마운트 시 리소스 정리
onUnmounted(() => {
  window.removeEventListener('resize', onWindowResize);
  if (renderer) {
    renderer.dispose();
  }
  if (model) {
    model.traverse((object) => {
      if (object.isMesh) {
        if (object.geometry) object.geometry.dispose();
        if (object.material) {
          if (Array.isArray(object.material)) {
            object.material.forEach(material => material.dispose());
          } else {
            object.material.dispose();
          }
        }
      }
    });
  }
  scene = null;
  camera = null;
  controls = null;
});

// fileUrl이 변경될 때 모델을 다시 로드하도록 watch 추가
watch(fileUrl, (newUrl) => {
  if (newUrl) {
    loadModel(newUrl);
  }
});
</script>

<style scoped>
.webgl-canvas {
  width: 100vw;
  height: 90vh;
  display: block;
}

.model-viewer-page {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.controls {
  margin: 1rem 0;
  display: flex;
  gap: 0.5rem;
}
</style>