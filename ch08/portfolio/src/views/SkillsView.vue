<script setup>
import { skillGroups } from '@/data/skills'
import SkillBar from '@/components/SkillBar.vue'
</script>

<template>
  <section class="page">
    <h1>기술 역량</h1>
    <p class="lead">
      실제 프로젝트에서 사용한 기술만 적었습니다.
      숙련도는 프로젝트 적용 범위를 기준으로 표시했습니다.
    </p>

    <div class="grid">
      <div v-for="g in skillGroups" :key="g.name" class="card">
        <h2 :style="{ color: g.color }">{{ g.name }}</h2>
        <SkillBar
          v-for="s in g.items"
          :key="s.name"
          :name="s.name"
          :level="s.level"
          :color="g.color"
        />
      </div>
    </div>
  </section>
</template>

<style scoped>
.grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.card h2 { font-size: 18px; margin: 0 0 10px; }
@media (max-width: 860px) {
  .grid { grid-template-columns: 1fr; }
}
</style>
