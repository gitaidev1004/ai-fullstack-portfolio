import axios from 'axios'
import router from '@/router'
import { useAuthStore } from '@/stores/auth'

/** Spring Boot (8080) 호출용 */
export const api = axios.create({
  baseURL: '/api',
  timeout: 10000,
  headers: { 'Content-Type': 'application/json' },
})

/** FastAPI (8000) 호출용 — AI 응답은 느려서 시간을 넉넉히 준다 */
export const aiApi = axios.create({
  baseURL: '/ai/api',
  timeout: 60000,
  headers: { 'Content-Type': 'application/json' },
})

/** 두 호출기에 공통 규칙을 붙인다 */
function attach(instance) {
  // 요청을 보내기 직전 — 토큰을 자동으로 넣는다
  instance.interceptors.request.use((config) => {
    const auth = useAuthStore()
    if (auth.token) {
      config.headers.Authorization = `Bearer ${auth.token}`
    }
    return config
  })

  // 응답을 받은 직후 — 공통 오류 처리
  instance.interceptors.response.use(
    (response) => response,
    (error) => {
      if (error.response) {
        const status = error.response.status

        if (status === 401) {
          // 토큰이 만료되었거나 잘못됨 → 로그아웃 후 로그인 화면으로
          useAuthStore().logout()
          router.push({ name: 'login' })
        } else if (status === 403) {
          alert('접근 권한이 없습니다.')
        }
      } else if (error.code === 'ECONNABORTED') {
        alert('응답 시간이 초과되었습니다. 잠시 후 다시 시도하세요.')
      } else {
        alert('서버에 연결할 수 없습니다. 서버가 실행 중인지 확인하세요.')
      }
      return Promise.reject(error)
    },
  )
}

attach(api)
attach(aiApi)
