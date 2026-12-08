<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRoute } from 'vue-router'
import { api } from '@/api/http'

const route = useRoute()
const jobId = Number(route.params.id ?? 1)

const job = ref(null)
const applications = ref([])
const loading = ref(false)
const evaluating = ref(false)

/** 개인정보 보호 — 이름은 성만 표시한다 */
function maskName(name) {
  if (!name) return '-'
  return name.charAt(0) + 'OO'
}

function scoreColor(score) {
  if (score >= 85) return 'var(--green)'
  if (score >= 70) return '#0d9488'
  if (score >= 50) return 'var(--orange)'
  return 'var(--red)'
}

const sorted = computed(() =>
  [...applications.value].sort(
    (a, b) => (b.matchScore ?? 0) - (a.matchScore ?? 0)))

const distribution = computed(() => {
  const buckets = [0, 0, 0, 0, 0]   // ~50, ~65, ~80, ~90, 90+
  for (const a of applications.value) {
    const s = a.matchScore ?? 0
    if (s < 50) buckets[0]++
    else if (s < 65) buckets[1]++
    else if (s < 80) buckets[2]++
    else if (s < 90) buckets[3]++
    else buckets[4]++
  }
  return buckets
})

async function load() {
  loading.value = true
  try {
    const [j, a] = await Promise.all([
      api.get(`/recruit/jobs/${jobId}`),
      api.get(`/recruit/jobs/${jobId}/applications`),
    ])
    job.value = j.data
    applications.value = a.data
  } finally {
    loading.value = false
  }
}

async function evaluateAll() {
  evaluating.value = true
  try {
    await api.post(`/recruit/jobs/${jobId}/evaluate`)
    await load()
  } finally {
    evaluating.value = false
  }
}

onMounted(load)
</script>

<template>
  <div class="container" v-if="job">
    <div class="card">
      <div style="display: flex; justify-content: space-between">
        <div>
          <h2>{{ job.title }}</h2>
          <p class="muted">
            필수: {{ job.requiredSkill }} · 우대: {{ job.preferSkill }}
          </p>
          <p class="muted">
            경력 {{ job.minYears }}년 이상 ·
            지원자 {{ applications.length }}명
          </p>
        </div>
        <button class="primary" :disabled="evaluating" @click="evaluateAll">
          {{ evaluating ? '분석 중...' : '전체 적합도 재분석' }}
        </button>
      </div>
    </div>

    <div class="card" style="margin-top: 14px">
      <h3>AI 매칭 순위</h3>
      <table style="margin-top: 8px">
        <thead>
          <tr>
            <th style="width: 60px">순위</th>
            <th style="width: 90px">지원자</th>
            <th style="width: 70px">경력</th>
            <th>보유 기술</th>
            <th style="width: 80px">적합도</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(a, i) in sorted" :key="a.id">
            <td>{{ i + 1 }}</td>
            <td>{{ maskName(a.applicant) }}</td>
            <td>{{ a.years }}년</td>
            <td class="muted">{{ a.skills }}</td>
            <td :style="{ color: scoreColor(a.matchScore ?? 0),
                          fontWeight: 600 }">
              {{ a.matchScore ?? '-' }}점
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-if="sorted.length" class="card ai" style="margin-top: 14px">
      <h3 style="color: var(--primary)">1위 지원자 분석 근거</h3>
      <p style="margin-top: 6px">{{ sorted[0].matchReason }}</p>
      <p class="muted" style="margin-top: 8px">
        적합도 점수는 참고 자료이며, 최종 판단은 담당자가 합니다.
      </p>
    </div>
  </div>
</template>

<style scoped>
.ai { background: #f7f9ff; border-color: var(--primary); }
</style>
