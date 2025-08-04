<template>
  <div class="container d-flex flex-column align-items-center my-5">
    <h2 class="mb-4 text-center">3D 모델 사진</h2>
    <div
      ref="viewer"
      class="mb-4 border rounded shadow"
      style="width: 100%; max-width: 720px; height: 500px;"
    ></div>

    <div class="mb-4 d-flex justify-content-center">
      <div class="btn-group" role="group" aria-label="배경 선택 버튼 그룹">
        <button
          v-for="bg in backgrounds"
          :key="bg"
          type="button"
          class="btn"
          :class="selected === bg ? 'btn-primary' : 'btn-outline-primary'"
          @click="selectBackground(bg)"
        >
          {{ bg }}
        </button>
      </div>
    </div>

    <button
      class="btn btn-success px-4 py-2"
      @click="submitSelection"
      :disabled="!selected"
      style="min-width: 120px;"
    >
      선택완료
    </button>
  </div>
</template>

<script>
import * as THREE from 'three'
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls'
import { PLYLoader } from 'three/examples/jsm/loaders/PLYLoader'
import axios from 'axios'

export default {
  data() {
    return {
      backgrounds: ['skyblue', 'black', 'gradient'],
      selected: null,
    }
  },
  mounted() {
    this.scene = null
    this.camera = null
    this.renderer = null
    this.controls = null
    this.modelMesh = null

    this.viewerEl = this.$refs.viewer

    axios.get('/api/get-3d-model/')
      .then(res => {
        const plyUrl = res.data?.ply_url || '/sample.ply'
        this.initThreeViewer(plyUrl)
      })
      .catch(() => {
        this.initThreeViewer('/sample.ply')
      })
  },
  methods: {
    selectBackground(bg) {
      this.selected = bg

      if (this.scene) {
        switch (bg) {
          case 'skyblue':
            this.scene.background = new THREE.Color('skyblue')
            break
          case 'black':
            this.scene.background = new THREE.Color('black')
            break
          case 'gradient':
            const texture = new THREE.TextureLoader().load('/gradient.jpg')
            this.scene.background = texture
            break
        }
      }
    },
    submitSelection() {
      this.$router.push('/page3')
    },
    initThreeViewer(plyPath) {
      if (!this.viewerEl) {
        console.error('viewerEl is null!')
        return
      }

      if (this.viewerEl.hasChildNodes()) {
        this.viewerEl.innerHTML = ''
      }

      this.scene = new THREE.Scene()
      this.camera = new THREE.PerspectiveCamera(
        75,
        this.viewerEl.clientWidth / this.viewerEl.clientHeight,
        0.1,
        1000
      )
      this.camera.position.z = 2

      this.renderer = new THREE.WebGLRenderer({ antialias: true })
      this.renderer.setSize(this.viewerEl.clientWidth, this.viewerEl.clientHeight)
      this.viewerEl.appendChild(this.renderer.domElement)

      const light = new THREE.DirectionalLight(0xffffff, 1)
      light.position.set(1, 1, 1).normalize()
      this.scene.add(light)

      const loader = new PLYLoader()
      loader.load(
        plyPath,
        (geometry) => {
          geometry.computeVertexNormals()
          const material = new THREE.MeshStandardMaterial({
            color: 0x0055ff,
            flatShading: true
          })
          this.modelMesh = new THREE.Mesh(geometry, material)
          this.scene.add(this.modelMesh)
        },
        undefined,
        (error) => {
          console.error('PLY 로드 실패:', error)
          if (plyPath !== '/sample.ply') {
            this.initThreeViewer('/sample.ply')
          }
        }
      )

      this.controls = new OrbitControls(this.camera, this.renderer.domElement)

      const animate = () => {
        requestAnimationFrame(animate)
        this.controls.update()
        this.renderer.render(this.scene, this.camera)
      }
      animate()
    }
  }
}
</script>

<style scoped>
/* 버튼 그룹 간격 더 주기 */
.btn-group .btn {
  min-width: 100px;
  margin: 0 6px;
  font-weight: 600;
  text-transform: capitalize;
}

/* 선택 완료 버튼 hover 효과 */
.btn-success:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
