"""번역 서비스 — 용어집을 적용한 일관된 번역"""
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from app.services.chain_service import build_model

LANGUAGES = {
    "ko": "한국어", "en": "English", "ja": "日本語",
    "zh": "中文", "es": "Español",
}

# 분야별 용어집 — 실제 서비스에서는 데이터베이스로 관리한다
GLOSSARIES = {
    "it": {
        "백엔드": "backend", "프론트엔드": "frontend",
        "배포": "deployment", "토큰": "token",
        "로그인": "sign in", "업무": "business",
        "저장소": "repository", "의존성": "dependency",
    },
    "biz": {
        "매출": "revenue", "고객": "customer",
        "계약": "contract", "분기": "quarter",
    },
    "none": {},
}

translate_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "너는 전문 번역가다. {source_name} 를 {target_name} 로 번역한다.\n"
     "규칙:\n"
     "1. 원문의 의미와 문단 구조를 그대로 유지한다.\n"
     "2. 아래 용어집에 있는 단어는 반드시 지정된 번역을 사용한다.\n"
     "3. 번역문만 출력한다. 설명이나 따옴표를 덧붙이지 않는다.\n\n"
     "용어집:\n{glossary}"),
    ("user", "{content}"),
])


def build_glossary_text(domain: str) -> str:
    """용어집을 프롬프트에 넣을 문자열로 만든다"""
    mapping = GLOSSARIES.get(domain, {})
    if not mapping:
        return "(없음)"
    return "\n".join("- {} → {}".format(k, v) for k, v in mapping.items())


def count_applied(domain: str, source: str, result: str) -> list[dict]:
    """용어집이 실제로 몇 번 적용되었는지 센다"""
    applied = []
    for word, translated in GLOSSARIES.get(domain, {}).items():
        if word in source:
            applied.append({
                "source": word,
                "target": translated,
                "count": result.lower().count(translated.lower()),
            })
    return applied


async def translate(content: str, source: str = "ko", target: str = "en",
                    domain: str = "it") -> dict:
    """용어집을 적용해 번역한다"""
    chain = translate_prompt | build_model(0.2) | StrOutputParser()

    result = await chain.ainvoke({
        "content": content[:6000],
        "source_name": LANGUAGES.get(source, source),
        "target_name": LANGUAGES.get(target, target),
        "glossary": build_glossary_text(domain),
    })

    return {
        "translated": result.strip(),
        "source_length": len(content),
        "target_length": len(result),
        "applied": count_applied(domain, content, result),
    }
