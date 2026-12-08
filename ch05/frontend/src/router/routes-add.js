// src/router/index.js 의 routes 배열에 추가합니다.
export const documentRoute = {
  path: '/documents',
  name: 'documents',
  component: () => import('@/views/DocumentView.vue'),
  meta: { title: '문서 질의응답', requiresAuth: true },
}

// src/App.vue 의 menus 배열에 추가합니다.
//   { to: '/documents', label: '문서 질의응답' },
