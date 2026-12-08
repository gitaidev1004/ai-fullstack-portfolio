# AI 풀스택 포트폴리오

Spring Boot 4 · FastAPI · Vue 3 기반 AI 서비스 통합 프로젝트

## 구성

| 폴더 | 기술 | 포트 | 설명 |
|---|---|---|---|
| `ai-backend` | FastAPI, Python 3.12 | 8000 | AI 기능 (OpenAI, LangChain, RAG) |
| `backend` | Spring Boot 4, Java 21 | 8080 | 회원·권한·업무 로직 |
| `frontend` | Vue 3, Vite | 5173 | 사용자 화면 |
| `infra` | Docker Compose | 5432/6379 | PostgreSQL, Redis |

## 실행 방법

```bash
# 1) 데이터베이스와 캐시
cd infra && docker compose up -d

# 2) AI 백엔드
cd ai-backend && uvicorn app.main:app --reload --port 8000

# 3) 메인 백엔드
cd backend && gradlew.bat bootRun

# 4) 프론트엔드
cd frontend && npm install && npm run dev
```

접속: http://localhost:5173

## 환경 변수

`.env.example` 을 복사해 `.env` 를 만들고 값을 채웁니다.
`OPENAI_API_KEY` 는 공개 저장소에 올리지 마십시오.

## 프로젝트 목록

1. AI 챗봇 — 스트리밍 응답, 대화 기록 저장
2. PDF 문서 질의응답 — RAG 기반 문서 검색
3. AI 블로그 생성기 — 주제 입력 시 초안 생성
4. AI 번역기 — 다국어 번역과 용어집 적용
5. AI LMS — 강의 관리와 자동 요약
6. AI 쇼핑몰 — 상품 추천과 리뷰 요약
7. AI 채용 플랫폼 — 이력서 매칭
8. 스마트 교통 플랫폼 — 실시간 데이터 분석
