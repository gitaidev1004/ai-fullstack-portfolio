<script setup>
import { ref, onMounted } from 'vue'
import { fetchGithubSummary } from '@/api/github'

const data = ref(null)
const error = ref('')
const loading = ref(true)

onMounted(async () => {
  try {
    data.value = await fetchGithubSummary()
  } catch (e) {
    // 실패해도 사이트 전체가 망가지면 안 된다
    error.value = 'GitHub 정보를 불러오지 못했습니다.'
  } finally {
    loading.value = false
  }
})
</script>

<template>
  <section class="gh card">
    <h2>GitHub 활동</h2>

    <p v-if="loading" class="msg">불러오는 중…</p>
    <p v-else-if="error" class="msg">{{ error }}</p>

    <template v-else>
      <div class="nums">
        <div><strong>{{ data.repoCount }}</strong><span>저장소</span></div>
        <div><strong>{{ data.stars }}</strong><span>받은 별</span></div>
        <div><strong>{{ data.user.followers }}</strong><span>팔로워</span></div>
      </div>

      <ul class="repos">
        <li v-for="r in data.recent" :key="r.name">
          <a :href="r.url" target="_blank" rel="noopener">{{ r.name }}</a>
          <span class="d">{{ r.description }}</span>
          <span class="m">{{ r.language }} · {{ r.updatedAt }}</span>
        </li>
      </ul>
    </template>
  </section>
</template>

<style scoped>
.gh { margin-top: 28px; }
.gh h2 { font-size: 18px; margin: 0 0 12px; }
.msg { color: var(--muted); }
.nums { display: flex; gap: 28px; margin-bottom: 14px; }
.nums strong { font-size: 24px; color: var(--primary); margin-right: 6px; }
.nums span { color: var(--muted); font-size: 14px; }
.repos { list-style: none; margin: 0; padding: 0; }
.repos li {
  display: grid; grid-template-columns: 160px 1fr 180px; gap: 10px;
  padding: 7px 0; border-top: 1px solid var(--line); font-size: 14px;
}
.repos .d { color: var(--ink); }
.repos .m { color: var(--muted); text-align: right; }
@media (max-width: 720px) {
  .repos li { grid-template-columns: 1fr; gap: 2px; }
  .repos .m { text-align: left; }
}
</style>
