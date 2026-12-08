<script setup>
import { profile } from '@/data/profile'
import { projects } from '@/data/projects'
import { computed } from 'vue'

// 대표로 보여 줄 네 건만 고른다 (8.4절에서 projects.js 작성)
const featured = computed(() => projects.filter((p) => p.featured).slice(0, 4))
</script>

<template>
  <section class="page">
    <!-- ① + ② 윗단 -->
    <div class="hero">
      <div class="intro">
        <p class="role">{{ profile.role }}</p>
        <h1 class="name">{{ profile.name }}</h1>
        <p v-for="(line, i) in profile.tagline" :key="i" class="line">
          {{ line }}
        </p>
        <div class="actions">
          <RouterLink class="btn" :to="{ name: 'projects' }">
            프로젝트 보기
          </RouterLink>
          <RouterLink class="btn ghost" :to="{ name: 'resume' }">
            이력서 PDF
          </RouterLink>
        </div>
      </div>

      <aside class="summary">
        <dl v-for="s in profile.summary" :key="s.label">
          <dt>{{ s.label }}</dt>
          <dd>{{ s.value }}</dd>
        </dl>
      </aside>
    </div>

    <!-- ③ 숫자 띠 -->
    <div class="stats">
      <div v-for="s in profile.stats" :key="s.label" class="stat">
        <strong>{{ s.value }}</strong>
        <span>{{ s.label }}</span>
      </div>
    </div>

    <!-- ④ 대표 프로젝트 -->
    <h2 class="sub">대표 프로젝트</h2>
    <div class="feat">
      <RouterLink
        v-for="p in featured"
        :key="p.id"
        class="fcard"
        :to="{ name: 'project-detail', params: { id: p.id } }"
      >
        <strong>{{ p.title }}</strong>
        <span>{{ p.summary }}</span>
        <em>자세히 보기 &gt;</em>
      </RouterLink>
    </div>
  </section>
</template>

<style scoped>
.hero {
  display: grid; grid-template-columns: 1fr 320px; gap: 24px;
  background: var(--dark); color: #fff; border-radius: var(--radius);
  padding: 34px 30px;
}
.role { color: #60a5fa; font-weight: 700; margin: 0 0 6px; }
.name { font-size: 42px; margin: 0 0 10px; }
.line { color: #cbd5e1; margin: 2px 0; }
.actions { margin-top: 18px; display: flex; gap: 10px; }
.summary {
  background: #1e293b; border: 1px solid #334155;
  border-radius: var(--radius); padding: 16px 18px;
}
.summary dl { display: flex; gap: 12px; margin: 0 0 8px; }
.summary dt { color: #94a3b8; width: 76px; flex: none; font-size: 14px; }
.summary dd { color: #e2e8f0; margin: 0; font-size: 14px; }
.stats {
  display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px;
  margin: 22px 0 30px;
}
.stat {
  background: var(--surface); border: 1px solid var(--line);
  border-radius: var(--radius); padding: 16px; text-align: center;
}
.stat strong { display: block; font-size: 30px; color: var(--primary); }
.stat span { color: var(--muted); font-size: 14px; }
.sub { font-size: 20px; margin: 0 0 12px; }
.feat { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }
.fcard {
  display: flex; flex-direction: column; gap: 4px;
  background: var(--surface); border: 1px solid var(--line);
  border-radius: var(--radius); padding: 16px; color: var(--ink);
}
.fcard:hover { border-color: var(--primary); text-decoration: none; }
.fcard strong { color: var(--primary); }
.fcard span { color: var(--muted); font-size: 14px; }
.fcard em { font-style: normal; color: var(--primary); font-size: 13px; }
@media (max-width: 860px) {
  .hero { grid-template-columns: 1fr; }
  .name { font-size: 32px; }
  .stats, .feat { grid-template-columns: repeat(2, 1fr); }
}
</style>
