<script setup>
defineProps({
  project: { type: Object, required: true },
})

// 분류별 색. 데이터에 색을 적지 않고 여기서 정한다.
const colors = { AI: '#7c3aed', 풀스택: '#2563eb', 인프라: '#ea580c' }
</script>

<template>
  <RouterLink
    class="pcard"
    :to="{ name: 'project-detail', params: { id: project.id } }"
  >
    <div class="thumb">{{ project.title }}</div>
    <strong class="t">{{ project.title }}</strong>
    <p class="s">{{ project.summary }}</p>
    <div class="foot">
      <span class="tag" :style="{ background: colors[project.category] }">
        {{ project.stack[0] }}
      </span>
      <span class="ch">{{ project.chapter }}</span>
    </div>
  </RouterLink>
</template>

<style scoped>
.pcard {
  display: block; background: var(--surface); color: var(--ink);
  border: 1px solid var(--line); border-radius: var(--radius);
  padding: 12px; transition: transform .15s ease, border-color .15s ease;
}
.pcard:hover {
  transform: translateY(-3px); border-color: var(--primary);
  text-decoration: none;
}
.thumb {
  height: 92px; border-radius: 8px; background: #e9edf2; display: flex;
  align-items: center; justify-content: center; color: #9aa3af;
  font-size: 14px; margin-bottom: 10px;
}
.t { display: block; font-size: 16px; }
.s { color: var(--muted); font-size: 14px; margin: 2px 0 10px; }
.foot {
  display: flex; align-items: center; justify-content: space-between;
}
.tag { color: #fff; font-size: 12px; padding: 2px 8px; border-radius: 5px; }
.ch { color: var(--muted); font-size: 12px; }
</style>
