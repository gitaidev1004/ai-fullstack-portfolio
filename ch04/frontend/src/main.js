import { createApp } from 'vue'
import { createPinia } from 'pinia'

import App from './App.vue'
import router from './router'
import './assets/main.css'

const app = createApp(App)

app.use(createPinia())   // 4.3절에서 사용할 상태 저장소
app.use(router)          // 4.2절에서 설정할 주소-화면 연결

app.mount('#app')        // index.html 의 <div id="app"> 자리에 붙인다
