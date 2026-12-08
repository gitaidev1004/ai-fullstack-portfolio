<script setup>
import { computed } from 'vue'

const props = defineProps({
  values: { type: Array, default: () => [] },
  labels: { type: Array, default: () => [] },
  color: { type: String, default: 'var(--primary)' },
})

const W = 520        // 그림 영역 너비
const H = 180        // 높이
const PAD = 26       // 아래 여백 (글자 자리)

const bars = computed(() => {
  const max = Math.max(...props.values, 1) * 1.2
  const gap = W / props.values.length

  return props.values.map((v, i) => {
    const barW = gap * 0.55
    const barH = (H - PAD) * (v / max)
    return {
      x: i * gap + (gap - barW) / 2,
      y: H - PAD - barH,
      w: barW,
      h: Math.max(barH, 2),
      value: v,
      label: props.labels[i] ?? '',
    }
  })
})
</script>

<template>
  <svg :viewBox="`0 0 ${W} ${H}`" style="width: 100%; height: auto">
    <!-- 바닥선 -->
    <line :x1="0" :y1="H - PAD" :x2="W" :y2="H - PAD"
          stroke="var(--line)" stroke-width="1" />

    <g v-for="(b, i) in bars" :key="i">
      <rect :x="b.x" :y="b.y" :width="b.w" :height="b.h"
            :fill="props.color" rx="3" />
      <text :x="b.x + b.w / 2" :y="b.y - 5" text-anchor="middle"
            font-size="11" fill="#6b7280">{{ b.value }}</text>
      <text :x="b.x + b.w / 2" :y="H - 8" text-anchor="middle"
            font-size="11" fill="#6b7280">{{ b.label }}</text>
    </g>
  </svg>
</template>
