<script setup>
import { RouterLink } from 'vue-router'
</script>

<template>
  <div class="container">
    <h1>AI 풀스택 포트폴리오</h1>
    <p class="muted">
      FastAPI · Spring Boot 4 · Vue 3 으로 만든 통합 프로젝트입니다.
    </p>

    <div class="grid grid-2" style="margin-top: 18px">
      <RouterLink to="/projects" class="card" style="text-decoration: none">
        <h3>프로젝트 목록</h3>
        <p class="muted">등록된 프로젝트를 확인합니다</p>
      </RouterLink>

      <RouterLink to="/chat" class="card" style="text-decoration: none">
        <h3>AI 챗봇</h3>
        <p class="muted">질문을 입력하면 AI가 답합니다</p>
      </RouterLink>
    </div>
  </div>
</template>
