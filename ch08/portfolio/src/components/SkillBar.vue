<script setup>
// 부모가 넘겨주는 값. required 는 '반드시 넘겨야 한다'는 뜻이다.
defineProps({
  name: { type: String, required: true },
  level: { type: Number, required: true },
  color: { type: String, default: '#2563eb' },
})
</script>

<template>
  <div class="bar">
    <span class="nm">{{ name }}</span>
    <div class="track">
      <div class="fill" :style="{ width: level + '%', background: color }" />
    </div>
    <span class="num">{{ level }}</span>
  </div>
</template>

<style scoped>
.bar {
  display: grid; grid-template-columns: 1fr 140px 28px;
  align-items: center; gap: 10px; padding: 5px 0;
}
.nm { font-size: 15px; }
.track { height: 7px; background: #e9edf2; border-radius: 4px; }
.fill { height: 100%; border-radius: 4px; transition: width .4s ease; }
.num { color: var(--muted); font-size: 13px; text-align: right; }
</style>
