import { createRouter, createWebHistory } from 'vue-router'
import page1_photo from '../views/page1_photo.vue'
import page1_video from '../views/page1_video.vue'
import page2_pick from '../views/page2_pick.vue'
import page2_3d from '../views/page2_3d.vue'
import page3 from '../views/page3.vue'
import page4 from '../views/page4.vue'
import debug from '../views/debug.vue'

import page1_2video from '../views/page1_2video.vue'
import capture from '@/views/capture.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/capture',
      name: 'capture',
      component: capture,
    },
    {
      path: '/debug',
      name: 'debug',
      component: debug,
    },
    {
      path: '/page1_photo',
      name: 'page1_photo',
      component: page1_photo,
    },
    {
      path: '/',
      name: 'page1_2video',
      component: page1_2video,
    },
    {
      path: '/page2_pick',
      name: 'page2_pick',
      component: page2_pick,
    },
        {
      path: '/page2_3d',
      name: 'page2_3d',
      component: page2_3d,
    },
    {
      path: '/page3',
      name: 'page3',
      component: page3,
    },
    {
      path: '/page4',
      name: 'page4',
      component: page4,
    },
  ],
})

export default router
