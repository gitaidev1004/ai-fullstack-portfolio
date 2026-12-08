<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()      // 현재 주소 정보 (파라미터 읽기)
const router = useRouter()    // 화면 이동 명령

const project = ref(null)

function load() {
  const id = Number(route.params.id)   // 주소의 :id 값
  // 4.4절에서 실제 API 호출로 바꿉니다.
  project.value = {
    id,
    title: 'AI 챗봇',
    description: 'FastAPI 스트리밍 응답을 사용하는 챗봇입니다.',
    status: 'DONE',
    techStack: 'FastAPI, OpenAI, Vue 3',
    repoUrl: 'https://github.com/gitaidev1004/chatbot',
    demoUrl: 'https://chat.example.com',
  }
}

onMounted(load)
</script>

<template>
  <div class="container" v-if="project">
    <button @click="router.back()">← 목록으로</button>

    <h2 style="margin-top: 12px">{{ project.title }}</h2>
    <p class="muted">{{ project.description }}</p>

    <div class="card" style="margin-top: 14px">
      <p><strong>기술 스택</strong> {{ project.techStack }}</p>
      <p><strong>저장소</strong>
        <a :href="project.repoUrl" target="_blank">{{ project.repoUrl }}</a>
      </p>
      <p><strong>데모</strong>
        <a :href="project.demoUrl" target="_blank">{{ project.demoUrl }}</a>
      </p>
    </div>
  </div>
</template>
