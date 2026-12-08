import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

const TOKEN_KEY = 'ai_token'
const USER_KEY = 'ai_user'

export const useAuthStore = defineStore('auth', () => {
  // ---------- 상태 ----------
  // 새로고침해도 유지되도록 브라우저 저장소에서 읽어 온다
  const token = ref(localStorage.getItem(TOKEN_KEY) || '')
  const user = ref(JSON.parse(localStorage.getItem(USER_KEY) || 'null'))

  // ---------- 계산된 값 ----------
  const isLoggedIn = computed(() => token.value !== '')
  const isAdmin = computed(() => user.value?.role === 'ADMIN')
  const displayName = computed(() => user.value?.username ?? '손님')

  // ---------- 동작 ----------
  function setAuth(newToken, newUser) {
    token.value = newToken
    user.value = newUser
    localStorage.setItem(TOKEN_KEY, newToken)
    localStorage.setItem(USER_KEY, JSON.stringify(newUser))
  }

  function logout() {
    token.value = ''
    user.value = null
    localStorage.removeItem(TOKEN_KEY)
    localStorage.removeItem(USER_KEY)
  }

  return {
    token, user,
    isLoggedIn, isAdmin, displayName,
    setAuth, logout,
  }
})
