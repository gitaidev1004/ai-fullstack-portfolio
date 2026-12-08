<script setup>
import { ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { authApi } from '@/api'

const route = useRoute()
const router = useRouter()
const auth = useAuthStore()

const email = ref('dev@example.com')
const password = ref('')
const error = ref('')
const loading = ref(false)

async function submit() {
  error.value = ''

  if (!email.value || !password.value) {
    error.value = '이메일과 비밀번호를 모두 입력하세요'
    return
  }

  loading.value = true
  try {
    const { data } = await authApi.login(email.value, password.value)
    auth.setAuth(data.access_token, data.user)

    // 가려던 화면이 있으면 그곳으로, 없으면 프로젝트 목록으로
    const target = route.query.redirect || '/projects'
    router.push(target)

  } catch (e) {
    if (e.response?.status === 401) {
      error.value = '이메일 또는 비밀번호가 올바르지 않습니다'
    } else {
      error.value = '로그인 중 문제가 발생했습니다'
    }
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="container" style="max-width: 420px; padding-top: 50px">
    <div class="card">
      <h2 style="text-align: center">로그인</h2>

      <p v-if="error" class="error" style="margin-top: 12px">{{ error }}</p>

      <div style="margin-top: 14px">
        <label class="muted">이메일</label>
        <input v-model="email" type="email" style="margin-top: 5px" />
      </div>

      <div style="margin-top: 12px">
        <label class="muted">비밀번호</label>
        <input v-model="password" type="password" style="margin-top: 5px"
               @keyup.enter="submit" />
      </div>

      <button class="primary" style="width: 100%; margin-top: 16px"
              :disabled="loading" @click="submit">
        {{ loading ? '로그인 중...' : '로그인' }}
      </button>
    </div>
  </div>
</template>
