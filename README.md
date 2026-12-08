# 2027 AI 풀스택 개발자 포트폴리오 완성 — 예제 소스 코드

Python 3.12 · FastAPI · Java 21 · Spring Boot 4 · Vue.js 3 · PostgreSQL ·
Docker · AWS

교재 본문에 실린 모든 소스 코드를 장(chapter)별로 담았습니다.

## 폴더 구성

```
ch01/   개발 환경 구축 (Docker Compose, 프로젝트 구조, 점검 스크립트)
ch02/   AI 백엔드 (FastAPI, JWT 인증, PostgreSQL, OpenAI, LangChain, RAG)
ch03/   Spring Boot 4 백엔드 (Java 21, Security, JPA, REST API)
ch04/   Vue.js 3 프론트엔드 (Composition API, Router, Pinia, Axios, Admin)
ch05/   AI 프로젝트 1~4 (챗봇, PDF QA, 블로그 생성기, 번역기)
ch06/   풀스택 프로젝트 5~8 (LMS, 쇼핑몰, 채용, 스마트 교통)
ch07/   배포·운영 (Dockerfile, Nginx, AWS, GitHub Actions, 모니터링)
ch08/   포트폴리오 통합 사이트 (Vue 3 사이트, 포트폴리오 API, 배포 설정)
```

## 실행 순서 (장별 README 참고)

1. `docker compose up -d` — PostgreSQL, Redis 기동
2. `ch02` FastAPI : `uvicorn app.main:app --reload --port 8000`
3. `ch03` Spring Boot : `./gradlew bootRun` (8080)
4. `ch04` Vue : `npm install && npm run dev` (5173)

## 주의

- `.env` 파일의 키 값은 모두 예시입니다. 실제 키로 바꿔 사용하고,
  저장소에 커밋하지 마십시오.
- 실습용 비밀번호와 시크릿은 학습 환경 전용입니다.
