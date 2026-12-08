<script setup>
import { ref, computed } from 'vue'
import { projects, categories } from '@/data/projects'
import ProjectCard from '@/components/ProjectCard.vue'

const active = ref('전체')     // 지금 눌린 분류

const shown = computed(() =>
  active.value === '전체'
    ? projects
    : projects.filter((p) => p.category === active.value)
)
</script>

<template>
  <section class="page">
    <h1>프로젝트</h1>

    <div class="bar">
      <div class="chips">
        <button
          v-for="c in categories"
          :key="c"
          :class="['chip', { on: active === c }]"
          @click="active = c"
        >{{ c }}</button>
      </div>
      <span class="count">{{ shown.length }}개 프로젝트</span>
    </div>

    <div class="grid">
      <ProjectCard v-for="p in shown" :key="p.id" :project="p" />
    </div>

    <p v-if="shown.length === 0" class="empty">
      해당 분류의 프로젝트가 없습니다.
    </p>
  </section>
</template>

<style scoped>
.bar {
  display: flex; align-items: center; justify-content: space-between;
  margin: 10px 0 16px;
}
.chips { display: flex; gap: 8px; }
.chip {
  border: 1px solid var(--line); background: #fff; color: var(--muted);
  padding: 6px 14px; border-radius: 16px; cursor: pointer; font-size: 14px;
}
.chip.on {
  background: var(--primary); border-color: var(--primary); color: #fff;
  font-weight: 600;
}
.count { color: var(--muted); font-size: 14px; }
.grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }
.empty { color: var(--muted); text-align: center; padding: 40px 0; }
@media (max-width: 1000px) {
  .grid { grid-template-columns: repeat(2, 1fr); }
}
@media (max-width: 560px) {
  .grid { grid-template-columns: 1fr; }
}
</style>
