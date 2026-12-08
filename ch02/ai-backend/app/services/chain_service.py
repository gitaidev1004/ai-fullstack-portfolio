"""LangChain 체인 모음"""
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from app.core.config import settings


def build_model(temperature: float = 0.7) -> ChatOpenAI:
    """공통 모델 객체를 만든다"""
    return ChatOpenAI(
        model=settings.openai_model,
        api_key=settings.openai_api_key,
        temperature=temperature,
        max_tokens=1200,
    )


# ---------- 1) 블로그 개요 생성 체인 ----------
outline_prompt = ChatPromptTemplate.from_messages([
    ("system", "너는 한국어 기술 블로그 편집자다. 개발자가 읽기 좋게 "
               "구체적인 소제목을 제안한다."),
    ("user", "주제: {topic}\n대상 독자: {audience}\n"
             "위 주제로 블로그 글의 개요를 5개 항목으로 만들어라."),
])

outline_chain = outline_prompt | build_model(0.7) | StrOutputParser()


# ---------- 2) 요약 체인 ----------
summary_prompt = ChatPromptTemplate.from_messages([
    ("system", "너는 문서 요약 전문가다. 핵심만 간결하게 정리한다."),
    ("user", "다음 글을 {sentences}문장으로 요약하라.\n\n{content}"),
])

summary_chain = summary_prompt | build_model(0.3) | StrOutputParser()


# ---------- 3) 구조화 출력 체인 (JSON) ----------
analyze_prompt = ChatPromptTemplate.from_messages([
    ("system", "너는 텍스트 분석기다. 반드시 JSON 형식으로만 답한다. "
               '형식: {{"sentiment": "긍정|부정|중립", '
               '"keywords": ["..."], "summary": "한 문장"}}'),
    ("user", "{content}"),
])

analyze_chain = analyze_prompt | build_model(0.0) | JsonOutputParser()


async def make_outline(topic: str, audience: str = "주니어 개발자") -> str:
    """블로그 개요를 생성한다"""
    return await outline_chain.ainvoke(
        {"topic": topic, "audience": audience})


async def summarize(content: str, sentences: int = 3) -> str:
    """긴 글을 요약한다"""
    return await summary_chain.ainvoke(
        {"content": content[:6000], "sentences": sentences})


async def analyze(content: str) -> dict:
    """감성과 키워드를 JSON으로 분석한다"""
    return await analyze_chain.ainvoke({"content": content[:4000]})
