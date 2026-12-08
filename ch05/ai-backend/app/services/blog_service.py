"""블로그 생성 체인 — 개요와 본문"""
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from app.services.chain_service import build_model

TONE_GUIDE = {
    "friendly": "친근한 말투로, 어려운 용어는 풀어서 설명한다.",
    "formal": "격식 있는 문어체로, 근거를 함께 제시한다.",
    "concise": "군더더기 없이 짧게, 핵심만 전달한다.",
}

# ---------- 개요 생성 ----------
outline_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "너는 한국어 기술 블로그 편집자다. 독자는 {audience} 이다. "
     "{tone_guide}\n"
     "반드시 아래 형식으로만 답한다. 다른 설명은 덧붙이지 않는다.\n"
     "1. 소제목 — 한 줄 설명\n"
     "2. 소제목 — 한 줄 설명\n"
     "(5개까지)"),
    ("user", "주제: {topic}"),
])

# ---------- 본문 생성 ----------
article_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "너는 한국어 기술 블로그 작가다. 독자는 {audience} 이다. "
     "{tone_guide}\n"
     "주어진 개요를 따라 본문을 작성한다. 각 소제목은 '## ' 로 "
     "시작하는 마크다운으로 적고, 소제목마다 3~5문장을 쓴다. "
     "코드 예시가 필요하면 짧게 포함한다."),
    ("user", "주제: {topic}\n\n개요:\n{outline}"),
])


def _tone(tone: str) -> str:
    return TONE_GUIDE.get(tone, TONE_GUIDE["friendly"])


async def make_outline(topic: str, audience: str, tone: str) -> str:
    """주제를 받아 개요 5개를 만든다"""
    chain = outline_prompt | build_model(0.7) | StrOutputParser()
    return await chain.ainvoke({
        "topic": topic,
        "audience": audience,
        "tone_guide": _tone(tone),
    })


async def make_article(topic: str, outline: str, audience: str,
                       tone: str) -> str:
    """개요를 받아 본문 초안을 만든다"""
    chain = article_prompt | build_model(0.8) | StrOutputParser()
    return await chain.ainvoke({
        "topic": topic,
        "outline": outline,
        "audience": audience,
        "tone_guide": _tone(tone),
    })


def parse_outline(text: str) -> list[dict]:
    """'1. 제목 — 설명' 형식을 구조화한다"""
    items = []
    for line in text.splitlines():
        line = line.strip()
        if not line or not line[0].isdigit():
            continue
        body = line.split(".", 1)[-1].strip()
        if "—" in body:
            title, desc = body.split("—", 1)
        elif "-" in body:
            title, desc = body.split("-", 1)
        else:
            title, desc = body, ""
        items.append({"title": title.strip(), "description": desc.strip()})
    return items
