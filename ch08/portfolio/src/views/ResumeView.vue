<script setup>
import { profile } from '@/data/profile'
import { projects } from '@/data/projects'
import { skillGroups } from '@/data/skills'
import { education, certificates, etc } from '@/data/resume'

function printResume() {
  window.print()     // 브라우저 인쇄창을 연다
}
</script>

<template>
  <section class="page resume">
    <!-- 인쇄할 때는 숨길 안내 줄 -->
    <div class="bar no-print">
      <p>
        아래 내용 그대로 인쇄됩니다. 인쇄창에서 대상을
        <strong>PDF로 저장</strong>으로 고르십시오.
      </p>
      <button class="btn" @click="printResume">PDF 내려받기</button>
    </div>

    <article class="sheet">
      <header class="top">
        <h1>{{ profile.name }}</h1>
        <p class="role">{{ profile.role }}</p>
        <p class="contact">
          {{ profile.email }}<br />{{ profile.github }}
        </p>
      </header>

      <h2>기술 스택</h2>
      <ul class="plain">
        <li v-for="g in skillGroups" :key="g.name">
          <b>{{ g.name }}</b> —
          {{ g.items.map((s) => s.name).join(', ') }}
        </li>
      </ul>

      <h2>프로젝트</h2>
      <div v-for="p in projects" :key="p.id" class="pr">
        <div class="prtop">
          <b>{{ p.title }}</b>
          <span>{{ p.period }} · {{ p.stack.join(' · ') }}</span>
        </div>
        <ul class="plain">
          <li v-for="(r, i) in p.role" :key="i">{{ r }}</li>
        </ul>
      </div>

      <h2>학력</h2>
      <ul class="plain">
        <li v-for="e in education" :key="e.title">
          {{ e.period }} · {{ e.title }}
        </li>
      </ul>

      <h2>자격</h2>
      <ul class="plain">
        <li v-for="c in certificates" :key="c.name">
          {{ c.date }} · {{ c.name }}
        </li>
      </ul>

      <h2>기타</h2>
      <ul class="plain">
        <li v-for="(t, i) in etc" :key="i">{{ t }}</li>
      </ul>
    </article>
  </section>
</template>

<style scoped>
.bar {
  display: flex; align-items: center; justify-content: space-between;
  gap: 16px; margin-bottom: 16px;
}
.bar p { color: var(--muted); font-size: 14px; margin: 0; }
.sheet {
  background: #fff; border: 1px solid var(--line);
  border-radius: var(--radius); padding: 36px 40px;
}
.top h1 { margin: 0; font-size: 30px; }
.role { color: var(--primary); margin: 2px 0 4px; font-weight: 600; }
.contact { color: var(--muted); font-size: 14px; margin: 0 0 10px; }
h2 {
  font-size: 16px; margin: 18px 0 6px;
  border-bottom: 1px solid var(--line); padding-bottom: 3px;
}
.plain { list-style: none; margin: 0; padding: 0; font-size: 14px; }
.plain li { padding: 2px 0; }
.pr { margin-bottom: 10px; }
.prtop {
  display: flex; justify-content: space-between; align-items: baseline;
}
.prtop span { color: var(--muted); font-size: 13px; }
</style>
