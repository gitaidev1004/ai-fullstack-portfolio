"""OpenAI 호출을 담당하는 서비스"""
import time
from collections.abc import AsyncGenerator

from openai import APIError, AsyncOpenAI, RateLimitError

from app.core.config import settings

client = AsyncOpenAI(api_key=settings.openai_api_key)

SYSTEM_PROMPT = (
    "너는 한국어로 답하는 친절한 개발 도우미다. "
    "모르는 것은 모른다고 말하고, 코드 예시는 간결하게 제시한다."
)


class OpenAIService:
    """채팅 응답 생성을 담당한다"""

    def __init__(self, model: str | None = None):
        self.model = model or settings.openai_model

    async def chat(self, message: str,
                   history: list[dict] | None = None) -> dict:
        """한 번에 전체 답변을 받아 돌려준다"""
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        if history:
            messages.extend(history[-10:])      # 최근 10개만 사용
        messages.append({"role": "user", "content": message})

        started = time.time()
        try:
            response = await client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=1000,
            )
        except RateLimitError:
            raise RuntimeError("요청이 너무 많습니다. 잠시 후 다시 시도하십시오.")
        except APIError as exc:
            raise RuntimeError("AI 서비스 오류: {}".format(exc)) from exc

        usage = response.usage
        return {
            "reply": response.choices[0].message.content,
            "model": self.model,
            "tokens": {
                "prompt": usage.prompt_tokens,
                "completion": usage.completion_tokens,
            },
            "elapsed_ms": int((time.time() - started) * 1000),
        }

    async def chat_stream(self, message: str) -> AsyncGenerator[str, None]:
        """답변을 조각 단위로 흘려보낸다"""
        stream = await client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message},
            ],
            temperature=0.7,
            stream=True,
        )
        async for chunk in stream:
            piece = chunk.choices[0].delta.content
            if piece:
                yield piece


openai_service = OpenAIService()
