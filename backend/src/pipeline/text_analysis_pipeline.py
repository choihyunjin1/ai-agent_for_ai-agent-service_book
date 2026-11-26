from typing import Literal

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

load_dotenv()


# ── 요약 결과 구조 ──
class ArticleSummary(BaseModel):
    bullets: list[str] = Field(description="3줄 요약 리스트")


# ── 감성 분석 결과 구조 ──
class ArticleSentiment(BaseModel):
    sentiment: Literal["긍정", "부정", "중립"]
    score: float = Field(ge=0.0, le=1.0, description="감성 강도")
    keywords: list[str] = Field(description="핵심 키워드 3개")


llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
# ── 요약 체인 ─-
summary_chain = ChatPromptTemplate.from_messages(
    [
        ("system", "당신은 텍스트 요약 전문가입니다."),
        ("human", "{article}을 3줄로 요약해줘."),
    ]
) | llm.with_structured_output(ArticleSummary)
# ── 감성 분석 체인 ──
sentiment_chain = ChatPromptTemplate.from_messages(
    [
        ("system", "당신은 감성 분석 전문가입니다."),
        ("human", "{article}의 감성과 핵심 키워드를 분석해줘."),
    ]
) | llm.with_structured_output(ArticleSentiment)
# ── 두 체인을 병렬 실행 ──
pipeline = RunnableParallel(
    summary=summary_chain,
    sentiment=sentiment_chain,
)
# ── 실행 ──
result = pipeline.invoke(
    {
        "article": "A사가 차세대 AI 가속기 칩 개발에 성공했다."
        "연산 속도 3배 향상과 전력 40% 절감을 동시에 달성했으며,"
        "내년 상반기 양산을 목표로 하고 있다."
    }
)
print("== 요약 ==")
for bullet in result["summary"].bullets:
    print(f"  • {bullet}")
print("\n== 감성 분석 ==")
s = result["sentiment"]
print(f"감성  : {s.sentiment} (점수: {s.score})")
print(f"키워드: {', '.join(s.keywords)}")
