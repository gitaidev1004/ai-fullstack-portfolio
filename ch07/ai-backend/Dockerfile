# ---------- 1단계: 의존성 설치 ----------
FROM python:3.12-slim AS builder

WORKDIR /app

# 빌드에만 필요한 도구 (최종 이미지에는 남지 않는다)
RUN apt-get update && apt-get install -y --no-install-recommends \
        gcc libpq-dev && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# ---------- 2단계: 실행 이미지 ----------
FROM python:3.12-slim

WORKDIR /app

# 실행에 필요한 라이브러리만 복사한다
RUN apt-get update && apt-get install -y --no-install-recommends \
        libpq5 curl && rm -rf /var/lib/apt/lists/*

COPY --from=builder /root/.local /root/.local
ENV PATH=/root/.local/bin:$PATH
ENV PYTHONUNBUFFERED=1
ENV TZ=Asia/Seoul

COPY app ./app

# 루트가 아닌 사용자로 실행한다 (보안)
RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
    CMD curl -fsS http://localhost:8000/api/health || exit 1

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", \
     "--workers", "2"]
