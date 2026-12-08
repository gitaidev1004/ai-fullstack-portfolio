"""RAG — 문서 색인과 질의응답"""
import re

from openai import AsyncOpenAI
from pypdf import PdfReader
from sqlalchemy import text as sql_text
from sqlalchemy.orm import Session

from app.core.config import settings

client = AsyncOpenAI(api_key=settings.openai_api_key)

CHUNK_SIZE = 500        # 한 조각의 글자 수
CHUNK_OVERLAP = 80      # 조각 사이 겹치는 글자 수
TOP_K = 4               # 검색해 올 조각 수


def extract_pages(file_path: str) -> list[tuple[int, str]]:
    """PDF에서 쪽 번호와 본문을 뽑아낸다"""
    reader = PdfReader(file_path)
    pages = []
    for no, page in enumerate(reader.pages, start=1):
        raw = page.extract_text() or ""
        cleaned = re.sub(r"\s+", " ", raw).strip()
        if cleaned:
            pages.append((no, cleaned))
    return pages


def split_text(content: str, size: int = CHUNK_SIZE,
               overlap: int = CHUNK_OVERLAP) -> list[str]:
    """긴 글을 겹치게 잘라 조각 목록을 만든다"""
    chunks, start = [], 0
    while start < len(content):
        end = start + size
        chunks.append(content[start:end])
        start = end - overlap
        if start <= 0:
            break
    return [c for c in chunks if c.strip()]


async def embed(texts: list[str]) -> list[list[float]]:
    """문장 목록을 임베딩 벡터 목록으로 바꾼다"""
    response = await client.embeddings.create(
        model=settings.embedding_model, input=texts)
    return [item.embedding for item in response.data]


async def index_document(db: Session, user_id: int, title: str,
                         file_name: str, file_path: str) -> dict:
    """PDF를 읽어 조각으로 나누고 임베딩을 저장한다"""
    pages = extract_pages(file_path)
    if not pages:
        raise ValueError("텍스트를 추출할 수 없는 PDF입니다 (이미지 PDF)")

    doc_id = db.execute(sql_text(
        "INSERT INTO document (user_id, title, file_name, page_count) "
        "VALUES (:u, :t, :f, :p) RETURNING id"),
        {"u": user_id, "t": title, "f": file_name, "p": len(pages)}
    ).scalar_one()

    total = 0
    for page_no, content in pages:
        chunks = split_text(content)
        if not chunks:
            continue
        vectors = await embed(chunks)
        for i, (chunk, vector) in enumerate(zip(chunks, vectors)):
            db.execute(sql_text(
                "INSERT INTO doc_chunk "
                "(document_id, chunk_index, page, content, embedding) "
                "VALUES (:d, :i, :p, :c, :e)"),
                {"d": doc_id, "i": total + i, "p": page_no,
                 "c": chunk, "e": str(vector)})
        total += len(chunks)

    db.execute(sql_text(
        "UPDATE document SET chunk_count = :c WHERE id = :d"),
        {"c": total, "d": doc_id})
    db.commit()
    return {"document_id": doc_id, "pages": len(pages), "chunks": total}


async def search(db: Session, document_id: int, question: str,
                 top_k: int = TOP_K) -> list[dict]:
    """질문과 가장 비슷한 조각을 찾는다"""
    vector = (await embed([question]))[0]
    rows = db.execute(sql_text(
        "SELECT page, content, 1 - (embedding <=> :q) AS score "
        "  FROM doc_chunk "
        " WHERE document_id = :d "
        " ORDER BY embedding <=> :q "
        " LIMIT :k"),
        {"q": str(vector), "d": document_id, "k": top_k}).mappings().all()
    return [dict(row) for row in rows]


async def ask(db: Session, document_id: int, question: str) -> dict:
    """근거를 찾아 답변을 생성한다"""
    found = await search(db, document_id, question)
    if not found:
        return {"answer": "문서에서 관련 내용을 찾지 못했습니다.",
                "sources": []}

    context = "\n\n".join(
        "[{}쪽] {}".format(r["page"], r["content"]) for r in found)

    response = await client.chat.completions.create(
        model=settings.openai_model,
        temperature=0.2,
        messages=[
            {"role": "system",
             "content": "아래 근거만 사용해 한국어로 답하라. 근거에 없는 "
                        "내용은 '문서에 없습니다'라고 답하고, 답변 끝에 "
                        "참고한 쪽 번호를 적어라."},
            {"role": "user",
             "content": "근거:\n{}\n\n질문: {}".format(context, question)},
        ],
    )
    return {
        "answer": response.choices[0].message.content,
        "sources": [{"page": r["page"], "score": round(r["score"], 3)}
                    for r in found],
    }
