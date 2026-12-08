import { fileURLToPath, URL } from 'node:url'

import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],

  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url)),
    },
  },

  server: {
    port: 5173,
    proxy: {
      // /api 로 시작하는 요청 → Spring Boot (8080)
      '/api': {
        target: 'http://localhost:8080',
        changeOrigin: true,
      },
      // /ai 로 시작하는 요청 → FastAPI (8000), 앞의 /ai 는 떼고 전달
      '/ai': {
        target: 'http://localhost:8000',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/ai/, ''),
      },
    },
  },
})
