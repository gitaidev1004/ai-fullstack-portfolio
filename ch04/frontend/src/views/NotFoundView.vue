<script setup>
import { RouterLink } from 'vue-router'
</script>

<template>
  <div class="container" style="text-align: center; padding-top: 60px">
    <h1 style="font-size: 48px">404</h1>
    <p class="muted">요청하신 주소를 찾을 수 없습니다.</p>
    <RouterLink to="/" style="display: inline-block; margin-top: 14px">
      첫 화면으로 돌아가기
    </RouterLink>
  </div>
</template>
