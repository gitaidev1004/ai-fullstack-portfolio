# ---------- 1단계: Vue 빌드 ----------
FROM node:22-alpine AS builder

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build          # dist 폴더가 만들어진다

# ---------- 2단계: Nginx 로 정적 파일 제공 ----------
FROM nginx:1.27-alpine

# 기본 설정을 지우고 우리 설정을 넣는다
RUN rm /etc/nginx/conf.d/default.conf
COPY nginx/app.conf /etc/nginx/conf.d/app.conf

COPY --from=builder /app/dist /usr/share/nginx/html

EXPOSE 80

HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
    CMD wget -q --spider http://localhost/ || exit 1

CMD ["nginx", "-g", "daemon off;"]
