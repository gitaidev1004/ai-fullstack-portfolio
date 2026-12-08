"""애플리케이션 설정 — .env 파일을 읽어 들인다"""
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """환경 변수를 타입이 있는 속성으로 노출한다"""

    # 서비스
    app_name: str = "AI Backend API"
    app_version: str = "0.1.0"
    debug: bool = True

    # 데이터베이스
    postgres_user: str = "aiuser"
    postgres_password: str = "aidev1234"
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "aidb"

    # 인증
    jwt_secret: str = "change-me"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60

    # AI
    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"
    embedding_model: str = "text-embedding-3-small"

    # CORS 허용 주소
    frontend_url: str = "http://localhost:5173"
    backend_url: str = "http://localhost:8080"

    model_config = SettingsConfigDict(
        env_file="../.env",          # 프로젝트 루트의 .env
        env_file_encoding="utf-8",
        extra="ignore",              # 모르는 항목은 무시
    )

    @property
    def database_url(self) -> str:
        """SQLAlchemy 접속 문자열"""
        return (
            "postgresql+psycopg://{u}:{p}@{h}:{port}/{db}".format(
                u=self.postgres_user, p=self.postgres_password,
                h=self.postgres_host, port=self.postgres_port,
                db=self.postgres_db)
        )


@lru_cache
def get_settings() -> Settings:
    """설정 객체를 한 번만 만들어 재사용한다"""
    return Settings()


settings = get_settings()
