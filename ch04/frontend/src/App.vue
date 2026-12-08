<script setup>
import { RouterLink, RouterView } from 'vue-router'

const menus = [
  { to: '/', label: '홈' },
  { to: '/projects', label: '프로젝트' },
  { to: '/chat', label: 'AI 챗봇' },
  { to: '/admin', label: '관리자' },
]
</script>

<template>
  <header class="topbar">
    <div class="inner">
      <RouterLink to="/" class="brand">AI Fullstack</RouterLink>

      <nav>
        <RouterLink v-for="m in menus" :key="m.to" :to="m.to">
          {{ m.label }}
        </RouterLink>
      </nav>

      <RouterLink to="/login" class="login">로그인</RouterLink>
    </div>
  </header>

  <main>
    <RouterView />
  </main>
</template>

<style scoped>
.topbar { background: #1f2937; }
.inner {
  max-width: 1120px; margin: 0 auto; padding: 12px 22px;
  display: flex; align-items: center; gap: 22px;
}
.brand { color: #fff; font-size: 17px; font-weight: 700;
         text-decoration: none; }
nav { display: flex; gap: 4px; flex: 1; }
nav a {
  color: #d1d5db; text-decoration: none; padding: 7px 12px;
  border-radius: 6px; font-size: 14px;
}
nav a:hover { background: #374151; color: #fff; }
nav a.router-link-active { background: var(--primary); color: #fff; }
.login { color: #d1d5db; font-size: 14px; text-decoration: none; }
</style>
