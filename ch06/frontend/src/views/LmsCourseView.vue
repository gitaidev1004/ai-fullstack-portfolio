<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRoute } from 'vue-router'
import { api } from '@/api/http'

const route = useRoute()
const courseId = Number(route.params.id ?? 1)

const lessons = ref([])
const current = ref(null)
const summary = ref('')
const cached = ref(false)
const progress = ref({ percent: 0, completed: 0, total: 0 })
const loading = ref(false)
const error = ref('')

const currentIndex = computed(() =>
  lessons.value.findIndex((l) => l.id === current.value?.id))

function formatTime(sec) {
  const m = String(Math.floor(sec / 60)).padStart(2, '0')
  const s = String(sec % 60).padStart(2, '0')
  return `${m}:${s}`
}

async function loadLessons() {
  const { data } = await api.get(`/lms/courses/${courseId}/lessons`)
  lessons.value = data
  if (data.length > 0) select(data[0])
}

async function loadProgress() {
  const { data } = await api.get(`/lms/courses/${courseId}/progress`)
  progress.value = data
}

async function select(lesson) {
  current.value = lesson
  summary.value = ''
  cached.value = false
  await loadSummary(false)
}

async function loadSummary(force) {
  if (!current.value) return
  loading.value = true
  error.value = ''
  try {
    const { data } = await api.get(
      `/lms/lessons/${current.value.id}/summary`, { params: { force } })
    summary.value = data.summary
    cached.value = data.cached
  } catch (e) {
    error.value = '요약을 불러오지 못했습니다'
  } finally {
    loading.value = false
  }
}

/** 시청 위치 저장 — 실제 서비스에서는 재생기 이벤트와 연결한다 */
async function saveProgress(watchedSec) {
  if (!current.value) return
  await api.post(`/lms/lessons/${current.value.id}/progress`,
                 { watchedSec })
  await loadProgress()
}

onMounted(async () => {
  await loadLessons()
  await loadProgress()
})
</script>

<template>
  <div class="container">
    <div style="display: grid; grid-template-columns: 1fr 300px; gap: 14px">
      <div>
        <!-- 강의 정보 -->
        <div class="card">
          <h2>스프링 부트로 배우는 REST API</h2>
          <p class="muted">
            김강사 · 전체 {{ progress.total }}차시 ·
            진도 {{ progress.completed }}/{{ progress.total }}
          </p>

          <div class="bar">
            <div class="fill" :style="{ width: progress.percent + '%' }"></div>
          </div>
          <p class="muted">{{ progress.percent }}% 수강 완료</p>

          <p v-if="current" style="margin-top: 8px">
            <strong>현재 차시: {{ current.seq }}. {{ current.title }}</strong>
          </p>
          <p v-if="current" class="muted">
            길이 {{ formatTime(current.durationSec) }}
          </p>

          <button v-if="current" style="margin-top: 10px"
                  @click="saveProgress(current.durationSec)">
            이 차시 수강 완료로 표시
          </button>
        </div>

        <!-- AI 요약 -->
        <div class="card ai" style="margin-top: 14px">
          <div style="display: flex; justify-content: space-between">
            <h3 style="color: var(--primary)">AI 강의 요약</h3>
            <button :disabled="loading" @click="loadSummary(true)"
                    style="padding: 4px 12px">다시 요약</button>
          </div>

          <p v-if="cached" class="muted">저장된 요약을 표시합니다</p>
          <p v-if="loading" class="muted">요약을 만드는 중입니다...</p>
          <p v-else-if="error" class="error">{{ error }}</p>
          <p v-else style="white-space: pre-wrap; margin-top: 8px">
            {{ summary }}
          </p>
        </div>
      </div>

      <!-- 차시 목록 -->
      <div class="card">
        <h3>차시 목록</h3>
        <div v-for="l in lessons" :key="l.id"
             :class="['lesson', l.id === current?.id ? 'on' : '']"
             @click="select(l)">
          {{ l.seq }}. {{ l.title }}
          <span v-if="l.hasSummary" class="muted">요약됨</span>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.bar { height: 10px; background: #e9edf2; border-radius: 5px;
       margin: 10px 0 6px; overflow: hidden; }
.fill { height: 100%; background: var(--primary); }
.ai { background: #f7f9ff; border-color: var(--primary); }
.lesson { padding: 8px 10px; border-radius: 6px; cursor: pointer;
          font-size: 13.5px; }
.lesson:hover { background: #f1f3f5; }
.lesson.on { background: #eef4ff; color: var(--primary);
             font-weight: 600; }
.lesson span { float: right; font-size: 11.5px; }
</style>
