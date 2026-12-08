<script setup>
import { ref } from 'vue'
import { profile } from '@/data/profile'

const menu = [
  { name: 'home', label: '소개' },
  { name: 'skills', label: '역량' },
  { name: 'projects', label: '프로젝트' },
  { name: 'resume', label: '이력서' },
  { name: 'contact', label: '연락처' },
]
const open = ref(false)     // 좁은 화면에서 메뉴 펼침 여부
</script>

<template>
  <header class="hd">
    <div class="wrap row">
      <RouterLink to="/" class="brand">{{ profile.name }}</RouterLink>

      <button class="toggle" @click="open = !open">메뉴</button>

      <nav :class="['nav', { open }]">
        <RouterLink
          v-for="m in menu"
          :key="m.name"
          :to="{ name: m.name }"
          class="item"
          @click="open = false"
        >{{ m.label }}</RouterLink>
      </nav>
    </div>
  </header>
</template>

<style scoped>
.hd { background: var(--dark); position: sticky; top: 0; z-index: 10; }
.row { display: flex; align-items: center; gap: 18px; height: 56px; }
.brand { color: #fff; font-weight: 700; font-size: 18px; }
.nav { display: flex; gap: 6px; margin-left: auto; }
.item {
  color: #cbd5e1; padding: 6px 12px; border-radius: 6px; font-size: 15px;
}
.item:hover { background: #1e293b; text-decoration: none; }
/* 현재 페이지 메뉴는 파랗게 칠한다 */
.item.router-link-active { background: var(--primary); color: #fff; }
.toggle { display: none; }
@media (max-width: 720px) {
  .toggle {
    display: block; margin-left: auto; background: none;
    border: 1px solid #334155; color: #e2e8f0; border-radius: 6px;
    padding: 5px 10px;
  }
  .nav {
    display: none; position: absolute; top: 56px; left: 0; right: 0;
    flex-direction: column; background: var(--dark); padding: 8px 20px;
  }
  .nav.open { display: flex; }
}
</style>
