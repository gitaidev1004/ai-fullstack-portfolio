<script setup>
import { ref, onMounted, computed } from 'vue'
import { aiApi } from '@/api/http'

const documents = ref([])
const selectedId = ref(null)
const question = ref('')
const answer = ref('')
const sources = ref([])
const uploading = ref(false)
const asking = ref(false)
const error = ref('')
const fileInput = ref(null)

const selected = computed(() =>
  documents.value.find((d) => d.id === selectedId.value) ?? null)

async function loadDocuments() {
  try {
    const { data } = await aiApi.get('/rag/documents')
    documents.value = data.documents
    if (!selectedId.value && documents.value.length > 0) {
      selectedId.value = documents.value[0].id
    }
  } catch (e) {
    error.value = '문서 목록을 불러오지 못했습니다'
  }
}

async function upload(event) {
  const file = event.target.files[0]
  if (!file) return

  if (!file.name.toLowerCase().endsWith('.pdf')) {
    error.value = 'PDF 파일만 올릴 수 있습니다'
    return
  }
  if (file.size > 20 * 1024 * 1024) {
    error.value = '20MB 이하만 올릴 수 있습니다'
    return
  }

  // 파일 전송에는 FormData 를 쓴다
  const form = new FormData()
  form.append('file', file)
  form.append('title', file.name.replace(/\.pdf$/i, ''))

  uploading.value = true
  error.value = ''
  try {
    const { data } = await aiApi.post('/rag/documents', form, {
      headers: { 'Content-Type': 'multipart/form-data' },
    })
    await loadDocuments()
    selectedId.value = data.document_id
    answer.value = ''
    sources.value = []
  } catch (e) {
    error.value = e.response?.data?.detail ?? '업로드에 실패했습니다'
  } finally {
    uploading.value = false
    if (fileInput.value) fileInput.value.value = ''   // 같은 파일 재선택 허용
  }
}

async function ask() {
  if (!selectedId.value || !question.value.trim()) return

  asking.value = true
  answer.value = ''
  sources.value = []
  try {
    const { data } = await aiApi.post('/rag/ask', {
      document_id: selectedId.value,
      question: question.value,
    })
    answer.value = data.answer
    sources.value = data.sources
  } catch (e) {
    error.value = '답변을 받지 못했습니다'
  } finally {
    asking.value = false
  }
}

onMounted(loadDocuments)
</script>

<template>
  <div class="container">
    <h2>PDF 문서 질의응답</h2>
    <p class="muted">
      올린 문서의 내용만 근거로 답하며, 참고한 쪽 번호를 함께 보여 줍니다.
    </p>

    <p v-if="error" class="error" style="margin-top: 12px">{{ error }}</p>

    <div style="display: grid; grid-template-columns: 260px 1fr;
                gap: 14px; margin-top: 14px">
      <!-- 왼쪽: 문서 목록 -->
      <div class="card">
        <h3>내 문서</h3>

        <input ref="fileInput" type="file" accept=".pdf"
               style="display: none" @change="upload" />
        <button class="primary" style="width: 100%; margin: 10px 0"
                :disabled="uploading" @click="fileInput.click()">
          {{ uploading ? '색인 중...' : '+ PDF 업로드' }}
        </button>

        <div v-for="d in documents" :key="d.id"
             :class="['doc', d.id === selectedId ? 'on' : '']"
             @click="selectedId = d.id; answer = ''">
          <strong>{{ d.title }}</strong>
          <p class="muted">{{ d.page_count }}쪽 · {{ d.chunk_count }}조각</p>
        </div>

        <p v-if="documents.length === 0" class="muted">
          올린 문서가 없습니다
        </p>
      </div>

      <!-- 오른쪽: 질의응답 -->
      <div>
        <div class="card">
          <h3>{{ selected ? selected.title : '문서를 선택하세요' }} 에 질문하기</h3>

          <div style="display: flex; gap: 8px; margin-top: 10px">
            <input v-model="question" placeholder="예) 연차는 며칠인가요?"
                   :disabled="!selectedId || asking" @keyup.enter="ask" />
            <button class="primary" style="width: 100px"
                    :disabled="!selectedId || asking" @click="ask">
              {{ asking ? '검색 중' : '질문' }}
            </button>
          </div>

          <div v-if="answer" style="margin-top: 14px">
            <p style="color: var(--green); font-weight: 600">답변</p>
            <p style="white-space: pre-wrap">{{ answer }}</p>
          </div>
        </div>

        <div v-if="sources.length" class="card" style="margin-top: 14px">
          <h3>근거로 사용한 문서 조각</h3>
          <table style="margin-top: 8px">
            <thead>
              <tr>
                <th style="width: 60px">쪽</th>
                <th style="width: 90px">유사도</th>
                <th>설명</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(s, i) in sources" :key="i">
                <td>{{ s.page }}</td>
                <td :style="{ color: s.score >= 0.8
                              ? 'var(--green)' : 'var(--muted)' }">
                  {{ s.score }}
                </td>
                <td class="muted">
                  {{ s.score >= 0.8 ? '매우 관련 높음' : '참고 수준' }}
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.doc {
  border: 1px solid var(--line); border-radius: 7px;
  padding: 9px 11px; margin-bottom: 8px; cursor: pointer;
}
.doc.on { border-color: var(--primary); background: #eef4ff; }
.doc p { margin-top: 2px; font-size: 12px; }
</style>
