import { createRouter, createWebHistory } from 'vue-router'

// 첫 화면은 바로 불러오고, 나머지는 눌렀을 때 불러온다.
// 이렇게 하면 첫 화면이 열리는 속도가 빨라진다.
import HomeView from '@/views/HomeView.vue'

const routes = [
  { path: '/', name: 'home', component: HomeView,
    meta: { title: '소개' } },
  { path: '/skills', name: 'skills',
    component: () => import('@/views/SkillsView.vue'),
    meta: { title: '역량' } },
  { path: '/projects', name: 'projects',
    component: () => import('@/views/ProjectsView.vue'),
    meta: { title: '프로젝트' } },
  { path: '/projects/:id', name: 'project-detail',
    component: () => import('@/views/ProjectDetailView.vue'),
    props: true,              // 주소의 :id 를 속성으로 넘긴다
    meta: { title: '프로젝트 상세' } },
  { path: '/resume', name: 'resume',
    component: () => import('@/views/ResumeView.vue'),
    meta: { title: '이력서' } },
  { path: '/contact', name: 'contact',
    component: () => import('@/views/ContactView.vue'),
    meta: { title: '연락처' } },
  // 없는 주소로 들어오면 첫 화면으로 보낸다
  { path: '/:pathMatch(.*)*', redirect: '/' },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  // 페이지를 옮길 때 항상 맨 위에서 시작하게 한다
  scrollBehavior: () => ({ top: 0 }),
})

// 브라우저 탭 제목을 페이지마다 바꾼다
router.afterEach((to) => {
  document.title = to.meta.title
    ? `${to.meta.title} · 김기태 포트폴리오`
    : '김기태 포트폴리오'
})

export default router
