<script setup>
import { ref, onMounted, onUnmounted, computed } from 'vue'
import { api } from '@/api/http'
import StatCard from '@/components/StatCard.vue'
import BarChart from '@/components/BarChart.vue'

const summary = ref(null)
const users = ref([])
const loading = ref(false)
const error = ref('')
const updatedAt = ref('')
let timer = null

const REFRESH_MS = 10000

const callValues = computed(() => summary.value?.dailyCalls ?? [])
const callLabels = computed(() => summary.value?.dailyLabels ?? [])

async function load() {
  loading.value = true
  error.value = ''
  try {
    const [s, u] = await Promise.all([
      api.get('/admin/summary'),
      api.get('/admin/users', { params: { size: 5 } }),
    ])
    summary.value = s.data
    users.value = u.data.content ?? u.data
    updatedAt.value = new Date().toLocaleTimeString('ko-KR')
  } catch (e) {
    error.value = '관리자 자료를 불러오지 못했습니다 (ADMIN 권한 필요)'
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  load()
  timer = setInterval(load, REFRESH_MS)
})

onUnmounted(() => {
  if (timer) clearInterval(timer)     // 반드시 정리한다
})
</script>

<template>
  <div class="container">
    <div style="display: flex; justify-content: space-between;
                align-items: baseline">
      <h2>관리자 대시보드</h2>
      <span class="muted">
        {{ updatedAt ? `갱신 ${updatedAt}` : '' }}
      </span>
    </div>

    <p v-if="error" class="error" style="margin-top: 12px">{{ error }}</p>

    <div class="grid grid-4" style="margin-top: 14px">
      <StatCard label="전체 사용자" :value="summary?.userCount" unit="명"
                :hint="`어제 +${summary?.newUserCount ?? 0}`" />
      <StatCard label="프로젝트" :value="summary?.projectCount" unit="개"
                color="var(--green)"
                :hint="`진행 ${summary?.doingCount ?? 0}`" />
      <StatCard label="오늘 AI 호출" :value="summary?.aiCallCount" unit="회"
                color="#7c3aed" :hint="summary?.aiCostText" />
      <StatCard label="평균 응답" :value="summary?.avgResponseMs" unit="ms"
                color="var(--orange)" :hint="summary?.p95Text" />
    </div>

    <div class="grid grid-2" style="margin-top: 14px">
      <div class="card">
        <h3>최근 7일 AI 호출</h3>
        <BarChart :values="callValues" :labels="callLabels"
                  color="#7c3aed" />
      </div>

      <div class="card">
        <h3>최근 가입 사용자</h3>
        <table style="margin-top: 8px">
          <thead>
            <tr>
              <th style="width: 60px">ID</th>
              <th>이메일</th>
              <th style="width: 80px">역할</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="u in users" :key="u.id">
              <td>{{ u.id }}</td>
              <td>{{ u.email }}</td>
              <td :style="{ color: u.role === 'ADMIN'
                            ? 'var(--red)' : 'var(--primary)' }">
                {{ u.role }}
              </td>
            </tr>
          </tbody>
        </table>
        <p v-if="users.length === 0" class="muted">자료가 없습니다</p>
      </div>
    </div>

    <p class="muted" style="margin-top: 12px">
      {{ REFRESH_MS / 1000 }}초마다 자동으로 갱신됩니다.
    </p>
  </div>
</template>
