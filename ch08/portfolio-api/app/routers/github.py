import time
import httpx
from fastapi import APIRouter, HTTPException
from app.config import GITHUB_USER, GITHUB_TOKEN, CACHE_SECONDS

router = APIRouter(prefix="/api/github", tags=["github"])

API = "https://api.github.com"
_cache: dict[str, tuple[float, dict]] = {}   # 주소 -> (저장시각, 응답)


def _headers() -> dict:
    h = {"Accept": "application/vnd.github+json"}
    if GITHUB_TOKEN:
        h["Authorization"] = f"Bearer {GITHUB_TOKEN}"
    return h


async def _get(path: str):
    """GitHub를 호출하되, 최근에 받은 값이 있으면 그대로 쓴다."""
    hit = _cache.get(path)
    if hit and time.time() - hit[0] < CACHE_SECONDS:
        return hit[1]

    async with httpx.AsyncClient(timeout=8.0) as client:
        res = await client.get(API + path, headers=_headers())

    if res.status_code == 404:
        raise HTTPException(status_code=404, detail="GitHub 사용자를 찾을 수 없습니다")
    if res.status_code == 403:
        # 횟수 제한. 오래된 값이라도 있으면 그것을 돌려준다.
        if hit:
            return hit[1]
        raise HTTPException(status_code=429, detail="GitHub 호출 한도를 초과했습니다")
    res.raise_for_status()

    data = res.json()
    _cache[path] = (time.time(), data)
    return data


@router.get("/summary")
async def summary():
    """프로필과 저장소를 묶어 화면에 필요한 값만 돌려준다."""
    user = await _get(f"/users/{GITHUB_USER}")
    repos = await _get(f"/users/{GITHUB_USER}/repos?sort=updated&per_page=100")

    # 포크한 저장소는 내 작업이 아니므로 뺀다
    mine = [r for r in repos if not r["fork"]]
    stars = sum(r["stargazers_count"] for r in mine)

    # 많이 쓴 언어 다섯 개
    lang_count: dict[str, int] = {}
    for r in mine:
        if r["language"]:
            lang_count[r["language"]] = lang_count.get(r["language"], 0) + 1
    languages = sorted(lang_count.items(), key=lambda x: -x[1])[:5]

    return {
        "user": {
            "login": user["login"],
            "avatar": user["avatar_url"],
            "followers": user["followers"],
            "html_url": user["html_url"],
        },
        "repoCount": len(mine),
        "stars": stars,
        "languages": [{"name": n, "count": c} for n, c in languages],
        "recent": [
            {
                "name": r["name"],
                "description": r["description"] or "",
                "language": r["language"] or "-",
                "stars": r["stargazers_count"],
                "url": r["html_url"],
                "updatedAt": r["updated_at"][:10],
            }
            for r in mine[:6]
        ],
    }
