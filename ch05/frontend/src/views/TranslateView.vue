<script setup>
import { ref, onMounted, computed } from 'vue'
import { aiApi } from '@/api/http'

const languages = ref([])
const domains = ref([])

const source = ref('ko')
const target = ref('en')
const domain = ref('it')
const content = ref(
  '이 서비스는 FastAPI로 만든 AI 백엔드와 Spring Boot 기반 업무 ' +
  '백엔드를 함께 사용합니다. 두 서버는 JWT 토큰을 공유하므로 ' +
  '사용자는 한 번만 로그인하면 됩니다.')

const result = ref('')
const applied = ref([])
const loading = ref(false)
const error = ref('')

const sourceLength = computed(() => content.value.length)

async function loadOptions() {
  try {
    const { data } = await aiApi.get('/translate/languages')
    languages.value = data.languages
    domains.value = data.domains
  } catch (e) {
    error.value = '언어 목록을 불러오지 못했습니다'
  }
}

function swap() {
  const temp = source.value
  source.value = target.value
  target.value = temp
  // 번역문이 있으면 원문 자리로 옮긴다
  if (result.value) {
    content.value = result.value
    result.value = ''
    applied.value = []
  }
}

async function run() {
  if (!content.value.trim()) return

  loading.value = true
  error.value = ''
  try {
    const { data } = await aiApi.post('/translate', {
      content: content.value,
      source: source.value,
      target: target.value,
      domain: domain.value,
    })
    result.value = data.translated
    applied.value = data.applied
  } catch (e) {
    error.value = '번역에 실패했습니다'
  } finally {
    loading.value = false
  }
}

async function copyResult() {
  if (!result.value) return
  await navigator.clipboard.writeText(result.value)
  alert('번역문을 복사했습니다')
}

onMounted(loadOptions)
</script>

<template>
  <div class="container">
    <h2>AI 번역기</h2>
    <p class="muted">용어집을 적용해 일관된 번역 결과를 만듭니다.</p>

    <p v-if="error" class="error" style="margin-top: 12px">{{ error }}</p>

    <!-- 설정 줄 -->
    <div class="card bar" style="margin-top: 14px">
      <select v-model="source" style="width: 150px">
        <option v-for="l in languages" :key="l.code" :value="l.code">
          {{ l.name }}
        </option>
      </select>

      <button @click="swap" title="원문과 번역문 바꾸기">⇄</button>

      <select v-model="target" style="width: 150px">
        <option v-for="l in languages" :key="l.code" :value="l.code">
          {{ l.name }}
        </option>
      </select>

      <select v-model="domain" style="width: 170px">
        <option v-for="d in domains" :key="d.code" :value="d.code">
          용어집: {{ d.name }}
        </option>
      </select>

      <button class="primary" style="width: 120px"
              :disabled="loading" @click="run">
        {{ loading ? '번역 중...' : '번역하기' }}
      </button>
    </div>

    <!-- 원문 / 번역문 -->
    <div class="grid grid-2" style="margin-top: 14px">
      <div class="card">
        <h3>원문</h3>
        <textarea v-model="content" rows="8"></textarea>
        <p class="muted">{{ sourceLength }}자</p>
      </div>

      <div class="card result">
        <div style="display: flex; justify-content: space-between">
          <h3>번역문</h3>
          <button v-if="result" @click="copyResult"
                  style="padding: 4px 12px">복사</button>
        </div>
        <p v-if="result" style="white-space: pre-wrap; margin-top: 8px">
          {{ result }}
        </p>
        <p v-else class="muted" style="margin-top: 8px">
          번역하기를 누르면 결과가 표시됩니다.
        </p>
      </div>
    </div>

    <!-- 용어집 적용 결과 -->
    <div v-if="applied.length" class="card" style="margin-top: 14px">
      <h3>적용된 용어집</h3>
      <table style="margin-top: 8px">
        <thead>
          <tr>
            <th style="width: 160px">원어</th>
            <th style="width: 200px">지정 번역</th>
            <th>적용 횟수</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(a, i) in applied" :key="i">
            <td>{{ a.source }}</td>
            <td>{{ a.target }}</td>
            <td :style="{ color: a.count > 0
                          ? 'var(--green)' : 'var(--muted)' }">
              {{ a.count }}회
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<style scoped>
.bar { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }
textarea {
  width: 100%; font-family: inherit; font-size: 14px; line-height: 1.7;
  padding: 10px; border: 1px solid var(--line); border-radius: 7px;
  resize: vertical; margin-top: 8px;
}
.result { background: #f7fbf9; border-color: #bbf7d0; }
</style>
