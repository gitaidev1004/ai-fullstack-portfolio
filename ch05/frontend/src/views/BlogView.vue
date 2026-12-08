<script setup>
import { ref } from 'vue'
import { aiApi } from '@/api/http'

const topic = ref('FastAPI 입문')
const audience = ref('주니어 개발자')
const tone = ref('friendly')

const items = ref([])
const rawOutline = ref('')
const article = ref('')
const loading = ref('')      // '' | 'outline' | 'article'
const error = ref('')
const elapsed = ref(0)

const TONES = [
  { value: 'friendly', label: '친근하게' },
  { value: 'formal', label: '격식 있게' },
  { value: 'concise', label: '간결하게' },
]

async function generateOutline() {
  error.value = ''
  loading.value = 'outline'
  article.value = ''
  const started = Date.now()
  try {
    const { data } = await aiApi.post('/blog/outline', {
      topic: topic.value,
      audience: audience.value,
      tone: tone.value,
    })
    items.value = data.items
    rawOutline.value = data.raw
    elapsed.value = ((Date.now() - started) / 1000).toFixed(1)
  } catch (e) {
    error.value = '개요를 만들지 못했습니다'
  } finally {
    loading.value = ''
  }
}

async function generateArticle() {
  if (!rawOutline.value) {
    error.value = '먼저 개요를 만들어 주세요'
    return
  }
  error.value = ''
  loading.value = 'article'
  try {
    const { data } = await aiApi.post('/blog/article', {
      topic: topic.value,
      audience: audience.value,
      tone: tone.value,
      outline: rawOutline.value,
    })
    article.value = data.markdown
  } catch (e) {
    error.value = '본문을 만들지 못했습니다'
  } finally {
    loading.value = ''
  }
}

async function copyAll() {
  const text = article.value || rawOutline.value
  if (!text) return
  await navigator.clipboard.writeText(text)
  alert('클립보드에 복사했습니다')
}
</script>

<template>
  <div class="container">
    <h2>AI 블로그 생성기</h2>
    <p class="muted">주제를 입력하면 개요를 만들고, 본문 초안까지 이어서 씁니다.</p>

    <p v-if="error" class="error" style="margin-top: 12px">{{ error }}</p>

    <div style="display: grid; grid-template-columns: 300px 1fr;
                gap: 14px; margin-top: 14px">
      <!-- 설정 -->
      <div>
        <div class="card">
          <h3>글 설정</h3>

          <label class="muted">주제</label>
          <input v-model="topic" style="margin: 4px 0 10px" />

          <label class="muted">대상 독자</label>
          <input v-model="audience" style="margin: 4px 0 10px" />

          <label class="muted">말투</label>
          <select v-model="tone" style="margin-top: 4px">
            <option v-for="t in TONES" :key="t.value" :value="t.value">
              {{ t.label }}
            </option>
          </select>
        </div>

        <div class="card" style="margin-top: 12px">
          <button class="primary" style="width: 100%"
                  :disabled="loading !== ''" @click="generateOutline">
            {{ loading === 'outline' ? '생성 중...' : '개요 생성' }}
          </button>
          <button style="width: 100%; margin-top: 8px"
                  :disabled="loading !== '' || items.length === 0"
                  @click="generateArticle">
            {{ loading === 'article' ? '작성 중...' : '본문까지 생성' }}
          </button>
        </div>
      </div>

      <!-- 결과 -->
      <div class="card">
        <div style="display: flex; justify-content: space-between">
          <h3>생성 결과</h3>
          <button v-if="items.length" @click="copyAll"
                  style="padding: 4px 12px">복사</button>
        </div>

        <p v-if="items.length === 0 && !loading" class="muted"
           style="margin-top: 10px">
          왼쪽에서 주제를 입력하고 개요 생성을 눌러 보세요.
        </p>

        <div v-for="(it, i) in items" :key="i" class="item">
          <strong>{{ i + 1 }}. {{ it.title }}</strong>
          <p class="muted">{{ it.description }}</p>
        </div>

        <p v-if="items.length" class="muted" style="margin-top: 8px">
          생성 {{ elapsed }}초
        </p>

        <div v-if="article" style="margin-top: 14px">
          <h3>본문 초안</h3>
          <pre class="article">{{ article }}</pre>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.item {
  border: 1px solid var(--line); border-radius: 7px;
  padding: 9px 12px; margin-top: 8px; background: #fbfcfd;
}
.item p { margin-top: 2px; font-size: 13px; }
.article {
  white-space: pre-wrap; font-family: inherit; font-size: 13.5px;
  line-height: 1.75; background: #fbfcfd; padding: 12px;
  border: 1px solid var(--line); border-radius: 7px;
  max-height: 420px; overflow-y: auto;
}
</style>
