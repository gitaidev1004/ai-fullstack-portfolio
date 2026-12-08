"""데이터베이스 연결과 세션 관리"""
from collections.abc import Generator

from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings

# 커넥션 풀: 연결을 미리 만들어 두고 빌려 쓴다
engine = create_engine(
    settings.database_url,
    pool_size=5,              # 기본 연결 수
    max_overflow=10,          # 몰릴 때 추가로 만들 수 있는 수
    pool_pre_ping=True,       # 끊긴 연결을 자동으로 걸러 낸다
    echo=settings.debug,      # 실행되는 SQL을 화면에 출력
)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)


class Base(DeclarativeBase):
    """모든 모델의 부모 클래스"""


def get_db() -> Generator[Session, None, None]:
    """요청 하나당 세션 하나를 빌려주고 끝나면 반납한다"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def check_connection() -> bool:
    """데이터베이스에 접속되는지 확인한다"""
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except Exception as exc:          # noqa: BLE001
        print("[DB] 접속 실패:", exc)
        return False
