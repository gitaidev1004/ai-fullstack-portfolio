<script setup>
import { profile } from '@/data/profile'
const year = new Date().getFullYear()
</script>

<template>
  <footer class="ft">
    <div class="wrap">
      <p>{{ profile.name }} · {{ profile.email }}</p>
      <p>
        <a :href="profile.github" target="_blank" rel="noopener">GitHub</a>
        · © {{ year }}
      </p>
    </div>
  </footer>
</template>

<style scoped>
.ft {
  background: #111827; color: #9ca3af; padding: 22px 0; font-size: 14px;
}
.ft p { margin: 2px 0; }
</style>
