<script setup>
// App.vue 의 script 와 template 중 바뀌는 부분만 모아 둔 예시입니다.
// 실제로는 App.vue 파일을 아래 내용에 맞게 고칩니다.
import { computed } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const router = useRouter()

// 관리자 메뉴는 ADMIN 에게만 보인다
const menus = computed(() => {
  const base = [
    { to: '/', label: '홈' },
    { to: '/projects', label: '프로젝트' },
    { to: '/chat', label: 'AI 챗봇' },
  ]
  if (auth.isAdmin) {
    base.push({ to: '/admin', label: '관리자' })
  }
  return base
})

function onLogout() {
  auth.logout()
  router.push('/login')
}
</script>

<template>
  <!-- 로그인 상태에 따라 다른 내용을 보여 준다 -->
  <template v-if="auth.isLoggedIn">
    <span class="muted" style="color: #d1d5db">
      {{ auth.displayName }} 님
    </span>
    <button @click="onLogout" style="margin-left: 8px">로그아웃</button>
  </template>
  <RouterLink v-else to="/login" class="login">로그인</RouterLink>
</template>
