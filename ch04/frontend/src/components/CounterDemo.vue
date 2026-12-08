<script setup>
import { ref, computed } from 'vue'

// ref 로 감싼 값은 바뀌면 화면이 자동으로 다시 그려진다
const count = ref(0)
const name = ref('')

// computed 는 다른 값이 바뀌면 자동으로 다시 계산된다
const doubled = computed(() => count.value * 2)
const message = computed(() => {
  if (count.value === 0) return '아직 누르지 않았습니다'
  if (count.value < 5) return '조금 눌렀습니다'
  return '많이 눌렀습니다'
})

function increase() {
  count.value = count.value + 1    // 코드 안에서는 .value 를 붙인다
}

function reset() {
  count.value = 0
}
</script>

<template>
  <div class="container">
    <h2>Composition API 연습</h2>
    <p class="muted">ref 로 만든 값이 바뀌면 화면이 저절로 다시 그려집니다.</p>

    <div class="card" style="margin-top: 14px">
      <p class="muted">누른 횟수</p>
      <p><strong style="font-size: 30px; color: var(--primary)">
        {{ count }}</strong> 회</p>
      <p>두 배: {{ doubled }}</p>
      <p style="color: var(--green)">상태: {{ message }}</p>

      <div style="margin-top: 12px">
        <button class="primary" @click="increase">누르기</button>
        <button @click="reset" style="margin-left: 8px">초기화</button>
      </div>
    </div>

    <div class="card" style="margin-top: 14px">
      <h3>입력과 즉시 반영 (v-model)</h3>
      <input v-model="name" placeholder="이름을 입력하세요"
             style="margin: 10px 0; max-width: 320px" />
      <p class="muted">{{ name.length }}글자</p>
      <p v-if="name"><strong>안녕하세요, {{ name }} 님!</strong></p>
    </div>
  </div>
</template>
