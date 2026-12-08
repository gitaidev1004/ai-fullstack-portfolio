<script setup>
import { computed } from 'vue'
import { projects } from '@/data/projects'

const props = defineProps({
  id: { type: [String, Number], required: true },
})

// 주소 값은 글자이므로 숫자로 바꿔 비교한다
const project = computed(() =>
  projects.find((p) => p.id === Number(props.id))
)

// 앞뒤 프로젝트로 넘어가는 링크용
const index = computed(() => projects.findIndex((p) => p.id === Number(props.id)))
const prev = computed(() => (index.value > 0 ? projects[index.value - 1] : null))
const next = computed(() =>
  index.value >= 0 && index.value < projects.length - 1
    ? projects[index.value + 1]
    : null
)
</script>

<template>
  <section v-if="project" class="page">
    <RouterLink :to="{ name: 'projects' }" class="back">
      &lt; 목록으로
    </RouterLink>

    <header class="hd">
      <h1>{{ project.title }}</h1>
      <span class="cat">{{ project.category }}</span>
    </header>
    <p class="lead">{{ project.summary }}</p>

    <div class="meta">
      <span>{{ project.period }}</span>
      <span>{{ project.chapter }}</span>
      <span>{{ project.stack.join(' · ') }}</span>
    </div>

    <div class="shot">{{ project.title }} 실행 화면</div>

    <h2>맡은 일</h2>
    <ul>
      <li v-for="(r, i) in project.role" :key="i">{{ r }}</li>
    </ul>

    <h2>기술 선택 이유</h2>
    <p>{{ project.why }}</p>

    <h2>막혔던 문제와 해결</h2>
    <p>{{ project.trouble }}</p>

    <div class="links">
      <a class="btn ghost" :href="project.repo" target="_blank"
         rel="noopener">GitHub</a>
      <a v-if="project.demo" class="btn" :href="project.demo"
         target="_blank" rel="noopener">데모</a>
    </div>

    <nav class="pager">
      <RouterLink
        v-if="prev"
        :to="{ name: 'project-detail', params: { id: prev.id } }"
      >&lt; {{ prev.title }}</RouterLink>
      <span v-else />
      <RouterLink
        v-if="next"
        :to="{ name: 'project-detail', params: { id: next.id } }"
      >{{ next.title }} &gt;</RouterLink>
    </nav>
  </section>

  <!-- 없는 번호로 들어온 경우 -->
  <section v-else class="page miss">
    <p>요청하신 프로젝트를 찾을 수 없습니다.</p>
    <RouterLink class="btn" :to="{ name: 'projects' }">
      목록으로 돌아가기
    </RouterLink>
  </section>
</template>

<style scoped>
.back { font-size: 14px; }
.hd { display: flex; align-items: center; gap: 12px; margin: 8px 0 0; }
.hd h1 { margin: 0; }
.cat {
  background: #ede9fe; color: #6d28d9; font-size: 13px; padding: 3px 10px;
  border-radius: 12px;
}
.meta { display: flex; gap: 14px; color: var(--muted); font-size: 14px; }
.shot {
  height: 220px; margin: 18px 0 8px; border-radius: var(--radius);
  background: #e9edf2; color: #9aa3af; display: flex; align-items: center;
  justify-content: center;
}
h2 { font-size: 18px; margin: 22px 0 6px; }
ul { margin: 0; padding-left: 20px; }
.links { display: flex; gap: 10px; margin-top: 22px; }
.pager {
  display: flex; justify-content: space-between; margin-top: 30px;
  padding-top: 14px; border-top: 1px solid var(--line); font-size: 14px;
}
.miss { text-align: center; padding: 70px 0; }
</style>
