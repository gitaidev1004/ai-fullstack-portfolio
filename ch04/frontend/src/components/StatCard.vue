<script setup>
// 부모 화면이 넘겨주는 값들을 선언한다
const props = defineProps({
  label: { type: String, required: true },
  value: { type: [Number, String], default: null },
  unit: { type: String, default: '' },
  color: { type: String, default: 'var(--primary)' },
  hint: { type: String, default: '' },
})
</script>

<template>
  <div class="card stat">
    <p class="muted">{{ props.label }}</p>
    <p class="value" :style="{ color: props.color }">
      <span v-if="props.value !== null">{{ props.value }}</span>
      <span v-else>-</span>
      <small>{{ props.unit }}</small>
    </p>
    <p v-if="props.hint" class="muted hint">{{ props.hint }}</p>
  </div>
</template>

<style scoped>
.value { font-size: 30px; font-weight: 700; line-height: 1.25; }
.value small { font-size: 14px; margin-left: 3px; font-weight: 500; }
.hint { font-size: 12px; }
</style>
