<script setup>
import { ref, nextTick, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()

const messages = ref([])     // { role, content }
const input = ref('')
const roomId = ref(null)
const sending = ref(false)
const scrollBox = ref(null)  // 대화 영역 DOM 참조

/** 새 말풍선이 생기면 맨 아래로 스크롤한다 */
async function scrollToBottom() {
  await nextTick()           // 화면이 다시 그려지기를 기다린다
  const box = scrollBox.value
  if (box) box.scrollTop = box.scrollHeight
}

async function send() {
  const text = input.value.trim()
  if (!text || sending.value) return

  messages.value.push({ role: 'user', content: text })
  messages.value.push({ role: 'assistant', content: '' })
  input.value = ''
  sending.value = true
  await scrollToBottom()

  const answer = messages.value[messages.value.length - 1]

  try {
    // 스트리밍은 fetch 로 받는다 (axios 는 조각 단위 수신이 어렵다)
    const response = await fetch('/ai/api/chat/stream', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${auth.token}`,
      },
      body: JSON.stringify({ message: text, room_id: roomId.value }),
    })

    if (!response.ok) throw new Error('요청 실패 ' + response.status)

    const reader = response.body.getReader()
    const decoder = new TextDecoder()
    let buffer = ''

    while (true) {
      const { done, value } = await reader.read()
      if (done) break

      buffer += decoder.decode(value, { stream: true })
      const lines = buffer.split('\n\n')
      buffer = lines.pop()          // 마지막 조각은 다음 회차로 넘긴다

      for (const line of lines) {
        if (!line.startsWith('data: ')) continue
        const payload = line.slice(6)
        if (payload === '[DONE]') continue

        const obj = JSON.parse(payload)
        if (obj.room_id) roomId.value = obj.room_id
        if (obj.delta) {
          answer.content += obj.delta
          await scrollToBottom()
        }
        if (obj.error) answer.content = '오류: ' + obj.error
      }
    }
  } catch (e) {
    answer.content = '응답을 받지 못했습니다. 서버 상태를 확인하세요.'
  } finally {
    sending.value = false
  }
}

onMounted(() => {
  messages.value.push({
    role: 'assistant',
    content: '안녕하세요. 개발 관련 질문을 입력해 주세요.',
  })
})
</script>

<template>
  <div class="container">
    <h2>AI 챗봇</h2>
    <p class="muted">답변이 생성되는 대로 한 글자씩 표시됩니다.</p>

    <div class="card chat-box" ref="scrollBox" style="margin-top: 14px">
      <div v-for="(m, i) in messages" :key="i"
           :class="['row', m.role === 'user' ? 'right' : 'left']">
        <div :class="['bubble', m.role]">
          <span v-if="m.content">{{ m.content }}</span>
          <span v-else class="muted">입력 중...</span>
        </div>
      </div>
    </div>

    <div style="display: flex; gap: 8px; margin-top: 12px">
      <input v-model="input" placeholder="메시지를 입력하세요"
             @keyup.enter="send" :disabled="sending" />
      <button class="primary" style="width: 110px"
              :disabled="sending" @click="send">
        {{ sending ? '전송 중' : '전송' }}
      </button>
    </div>
  </div>
</template>

<style scoped>
.chat-box { height: 420px; overflow-y: auto; }
.row { display: flex; margin-bottom: 10px; }
.row.right { justify-content: flex-end; }
.bubble {
  max-width: 72%; padding: 9px 13px; border-radius: 10px;
  white-space: pre-wrap; line-height: 1.6;
}
.bubble.user { background: var(--primary); color: #fff; }
.bubble.assistant { background: #f1f3f5; color: var(--text); }
</style>
