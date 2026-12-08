<script setup>
import { ref, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { projectApi } from '@/api'

const projects = ref([])
const page = ref(0)
const totalPages = ref(0)
const total = ref(0)
const loading = ref(false)
const error = ref('')

const STATUS_LABEL = { TODO: '대기', DOING: '진행', DONE: '완료' }
const STATUS_COLOR = { TODO: 'var(--muted)', DOING: 'var(--orange)',
                       DONE: 'var(--green)' }

async function load(target = 0) {
  loading.value = true
  error.value = ''
  try {
    const { data } = await projectApi.list({ page: target, size: 10 })
    projects.value = data.content
    page.value = data.number
    totalPages.value = data.totalPages
    total.value = data.totalElements
  } catch (e) {
    error.value = '목록을 불러오지 못했습니다'
    projects.value = []
  } finally {
    loading.value = false
  }
}

function formatDate(iso) {
  return iso ? iso.substring(0, 10) : '-'
}

onMounted(() => load(0))
</script>

<template>
  <div class="container">
    <div style="display: flex; justify-content: space-between;
                align-items: baseline">
      <h2>프로젝트 목록</h2>
      <span class="muted">전체 {{ total }}건</span>
    </div>

    <p v-if="error" class="error" style="margin-top: 12px">{{ error }}</p>

    <div class="card" style="margin-top: 14px">
      <table>
        <thead>
          <tr>
            <th style="width: 70px">번호</th>
            <th>제목</th>
            <th style="width: 100px">상태</th>
            <th style="width: 100px">등록자</th>
            <th style="width: 110px">등록일</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="p in projects" :key="p.id">
            <td>{{ p.id }}</td>
            <td><RouterLink :to="`/projects/${p.id}`">{{ p.title }}</RouterLink></td>
            <td :style="{ color: STATUS_COLOR[p.status] }">
              {{ STATUS_LABEL[p.status] ?? p.status }}
            </td>
            <td>{{ p.ownerName }}</td>
            <td>{{ formatDate(p.createdAt) }}</td>
          </tr>
        </tbody>
      </table>

      <p v-if="loading" class="muted">불러오는 중...</p>
      <p v-else-if="projects.length === 0" class="muted">
        등록된 프로젝트가 없습니다
      </p>

      <div v-if="totalPages > 1" style="display: flex; gap: 12px;
           justify-content: center; margin-top: 14px">
        <button :disabled="page === 0" @click="load(page - 1)">이전</button>
        <span style="align-self: center">{{ page + 1 }} / {{ totalPages }}</span>
        <button :disabled="page + 1 >= totalPages" @click="load(page + 1)">
          다음
        </button>
      </div>
    </div>
  </div>
</template>
