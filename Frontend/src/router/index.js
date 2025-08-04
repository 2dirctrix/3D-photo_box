import FileUpload from '@/views/FileUpload.vue'
import QRCode from '@/views/QRCode.vue'
import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  // history: createWebHistory(import.meta.env.VITE_BASE_URL),
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: FileUpload,
    },
    {
      path: '/qr/:uuid',
      name: 'qrcode',
      component: QRCode,
    },
    {
      path: '/file/:uuid',
      name: 'file',
      // route level code-splitting
      // this generates a separate chunk (About.[hash].js) for this route
      // which is lazy-loaded when the route is visited.
      component: () => import('@/views/ModelThree.vue'),
    },
    {
      path: '/file_obj/:uuid',
      name: 'file_obj',
      component: () => import('@/views/ModelThreeObj.vue'),
    },
    {
      path: '/file_old/:uuid',
      name: 'file_old',
      component: () => import('@/views/ModelViewer.vue'),
    },
    {
      path: '/files/:uuid',
      name: 'files',
      component: () => import('@/views/PhotoView.vue'),
    },
    {
      path: '/404',
      name: 'NotFound',
      component: () => import('@/views/NotFound.vue'),
    },
    {
      path: '/:catchAll(.*)',
      redirect: '/404',
    },
  ],
})

export default router
