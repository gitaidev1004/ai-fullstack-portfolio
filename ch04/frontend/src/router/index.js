import { createRouter, createWebHistory } from 'vue-router'

import HomeView from '@/views/HomeView.vue'
import ProjectListView from '@/views/ProjectListView.vue'
import ProjectDetailView from '@/views/ProjectDetailView.vue'
import NotFoundView from '@/views/NotFoundView.vue'

const routes = [
  { path: '/', name: 'home', component: HomeView,
    meta: { title: '홈' } },

  { path: '/projects', name: 'projects', component: ProjectListView,
    meta: { title: '프로젝트', requiresAuth: true } },

  // 콜론이 붙은 부분은 변하는 값이다. props: true 로 넘길 수도 있다.
  { path: '/projects/:id', name: 'project-detail',
    component: ProjectDetailView,
    meta: { title: '프로젝트 상세', requiresAuth: true } },

  // 느리게 불러오기 — 그 화면에 들어갈 때 비로소 내려받는다
  { path: '/login', name: 'login',
    component: () => import('@/views/LoginView.vue'),
    meta: { title: '로그인' } },

  { path: '/chat', name: 'chat',
    component: () => import('@/views/ChatView.vue'),
    meta: { title: 'AI 챗봇', requiresAuth: true } },

  { path: '/admin', name: 'admin',
    component: () => import('@/views/AdminView.vue'),
    meta: { title: '관리자', requiresAuth: true, requiresAdmin: true } },

  // 위에 해당하지 않는 모든 주소
  { path: '/:pathMatch(.*)*', name: 'not-found', component: NotFoundView },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior() {
    return { top: 0 }      // 화면을 바꿀 때 맨 위로 올린다
  },
})

// 화면이 바뀔 때마다 브라우저 탭 제목을 바꾼다
router.afterEach((to) => {
  document.title = `${to.meta.title ?? 'AI 풀스택'} - 포트폴리오`
})

export default router
