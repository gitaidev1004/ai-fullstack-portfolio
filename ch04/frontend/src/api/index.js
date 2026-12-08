import { api, aiApi } from './http'

/** 인증 — Spring Boot 와 FastAPI 중 어느 쪽으로도 로그인할 수 있다 */
export const authApi = {
  register(body) {
    return aiApi.post('/auth/register', body)
  },
  login(email, password) {
    return aiApi.post('/auth/login', { email, password })
  },
  me() {
    return aiApi.get('/auth/me')
  },
}

/** 프로젝트 — Spring Boot */
export const projectApi = {
  list(params = {}) {
    return api.get('/projects', { params })
  },
  get(id) {
    return api.get(`/projects/${id}`)
  },
  create(body) {
    return api.post('/projects', body)
  },
  update(id, body) {
    return api.put(`/projects/${id}`, body)
  },
  remove(id) {
    return api.delete(`/projects/${id}`)
  },
}

/** AI — FastAPI */
export const chatApi = {
  send(message) {
    return aiApi.post('/chat', { message })
  },
  summary(content, sentences = 3) {
    return aiApi.post('/ai/summary', { content, sentences })
  },
  analyze(content) {
    return aiApi.post('/ai/analyze', { content })
  },
}
