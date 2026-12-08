/**
 * 라우터 가드 — router/index.js 에서 불러 사용합니다.
 *   import { installGuard } from './guard'
 *   installGuard(router)
 */
import { useAuthStore } from '@/stores/auth'

export function installGuard(router) {
  router.beforeEach((to) => {
    const auth = useAuthStore()

    // 1) 로그인이 필요한 화면인데 로그인하지 않았다면
    if (to.meta.requiresAuth && !auth.isLoggedIn) {
      return { name: 'login', query: { redirect: to.fullPath } }
    }

    // 2) 관리자 전용 화면인데 관리자가 아니라면
    if (to.meta.requiresAdmin && !auth.isAdmin) {
      return { name: 'home' }
    }

    // 3) 이미 로그인했는데 로그인 화면으로 가려 한다면
    if (to.name === 'login' && auth.isLoggedIn) {
      return { name: 'home' }
    }

    return true      // 그 밖에는 통과
  })
}
