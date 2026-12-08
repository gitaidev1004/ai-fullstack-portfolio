import os
from dotenv import load_dotenv

load_dotenv()

GITHUB_USER = os.getenv("GITHUB_USER", "")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")      # 없으면 익명 호출
CACHE_SECONDS = int(os.getenv("CACHE_SECONDS", "600"))
ALLOW_ORIGIN = os.getenv("ALLOW_ORIGIN", "http://localhost:5173")
