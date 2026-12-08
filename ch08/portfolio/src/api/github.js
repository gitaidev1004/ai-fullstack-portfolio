import axios from 'axios'

// 개발 중에는 vite.config.js의 proxy가, 배포 후에는 Nginx가
// /api 를 포트폴리오 API로 넘겨 준다.
const http = axios.create({ baseURL: '/api', timeout: 9000 })

export async function fetchGithubSummary() {
  const { data } = await http.get('/github/summary')
  return data
}
