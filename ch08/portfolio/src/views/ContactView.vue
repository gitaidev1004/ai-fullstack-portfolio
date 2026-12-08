<script setup>
import { reactive, ref, computed } from 'vue'
import axios from 'axios'
import { profile } from '@/data/profile'

const form = reactive({ name: '', email: '', content: '', website: '' })
const sending = ref(false)
const done = ref(false)
const error = ref('')

// 보내기 전에 화면에서 먼저 확인한다
const errors = computed(() => ({
  name: form.name.trim().length < 2 ? '이름을 2자 이상 입력하세요' : '',
  email: /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(form.email)
    ? '' : '이메일 형식이 올바르지 않습니다',
  content: form.content.trim().length < 10
    ? '내용을 10자 이상 입력하세요' : '',
}))
const valid = computed(() => Object.values(errors.value).every((v) => !v))

async function submit() {
  if (!valid.value || sending.value) return
  sending.value = true
  error.value = ''
  try {
    await axios.post('/api/contact', { ...form })
    done.value = true
  } catch (e) {
    error.value = e.response?.data?.detail || '전송에 실패했습니다.'
  } finally {
    sending.value = false
  }
}
</script>

<template>
  <section class="page">
    <h1>연락처</h1>
    <p class="lead">
      채용 문의나 협업 제안은 아래 양식 또는 이메일로 보내 주십시오.
    </p>

    <div class="grid">
      <div class="card info">
        <dl><dt>이메일</dt><dd>{{ profile.email }}</dd></dl>
        <dl><dt>GitHub</dt>
          <dd>
            <a :href="profile.github" target="_blank" rel="noopener">
              {{ profile.githubUser }}
            </a>
          </dd>
        </dl>
        <dl><dt>지역</dt><dd>{{ profile.location }}</dd></dl>
        <p class="note">평일 기준 하루 안에 회신드립니다.</p>
      </div>

      <form class="card" @submit.prevent="submit">
        <p v-if="done" class="ok">보내 주셔서 감사합니다. 곧 회신드리겠습니다.</p>

        <template v-else>
          <label>이름
            <input v-model="form.name" type="text" maxlength="40" />
            <em v-if="form.name && errors.name">{{ errors.name }}</em>
          </label>

          <label>이메일
            <input v-model="form.email" type="email" maxlength="120" />
            <em v-if="form.email && errors.email">{{ errors.email }}</em>
          </label>

          <label>내용
            <textarea v-model="form.content" rows="6" maxlength="2000" />
            <em v-if="form.content && errors.content">{{ errors.content }}</em>
          </label>

          <!-- 사람에게는 보이지 않는 칸 -->
          <input v-model="form.website" class="hp" tabindex="-1"
                 autocomplete="off" />

          <p v-if="error" class="err">{{ error }}</p>

          <button class="btn" :disabled="!valid || sending">
            {{ sending ? '보내는 중…' : '보내기' }}
          </button>
        </template>
      </form>
    </div>
  </section>
</template>

<style scoped>
.grid { display: grid; grid-template-columns: 300px 1fr; gap: 16px; }
.info dl { display: flex; gap: 12px; margin: 0 0 8px; }
.info dt { width: 64px; color: var(--muted); flex: none; }
.info dd { margin: 0; }
.note { color: var(--muted); font-size: 14px; margin-top: 14px; }
label { display: block; margin-bottom: 12px; font-size: 14px; }
input, textarea {
  width: 100%; margin-top: 4px; padding: 9px 11px;
  border: 1px solid var(--line); border-radius: 8px; font: inherit;
  font-size: 15px;
}
input:focus, textarea:focus { outline: 2px solid var(--primary); }
em { color: #dc2626; font-style: normal; font-size: 13px; }
.err { color: #dc2626; font-size: 14px; }
.ok { color: #047857; }
.hp { display: none; }
button:disabled { opacity: .5; cursor: not-allowed; }
@media (max-width: 760px) {
  .grid { grid-template-columns: 1fr; }
}
</style>
