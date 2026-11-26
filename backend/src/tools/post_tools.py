import json

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import ToolException, tool

from pydantic import BaseModel, Field

from src.prompts import REWRITE_PROMPT, SENTIMENT_PROMPT, SUMMARY_KO_PROMPT

load_dotenv()

_llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
_parser = StrOutputParser()

# ═══════════════
# Tool 1: 글 요약
# ═══════════════
_summary_chain = SUMMARY_KO_PROMPT | _llm | _parser


@tool(parse_docstring=True)
def summarize_post(article: str) -> str:
    """게시글을 핵심만 정리해서 3줄로 요약합니다.
    '요약해줘', '핵심만 알려줘', '간단히 정리해줘' 같은 요청이 들어올 때 사용합니다.

    Args:
        article: 요약할 게시글, 최소 10자 이상)

    Returns:
        3줄 요약 결과
    """
    if len(article.strip()) < 10:
        raise ToolException(
            "게시글 내용이 너무 짧습니다. 최소 10자 이상의 텍스트를 입력해 주세요."
        )
    return _summary_chain.invoke({"article": article})


# ═══════════════
# Tool 2: 감성 분석
# ═══════════════
_sentiment_chain = SENTIMENT_PROMPT | _llm | JsonOutputParser()


@tool(parse_docstring=True)
def analyze_sentiment(article: str) -> str:
    """게시글의 감성을 분석합니다.
    긍정/부정/중립 분류와 감성 강도를 확인할 때 사용합니다.

    Args:
        article: 감성을 분석할 게시글 텍스트

    Returns:
        감성 분석 결과 JSON 문자열
    """
    try:
        result = _sentiment_chain.invoke({"article": article})
        return json.dumps(result, ensure_ascii=False)
    except Exception as e:
        raise ToolException(f"감성 분석 중 오류 발생: {e}") from e


# ═══════════════
# Tool 3: 재작성
# ═══════════════
class RewriteInput(BaseModel):
    """재작성 Tool의 입력 구조"""

    article: str = Field(description="재작성할 게시글")
    audience: str = Field(
        description="대상 독자 예: '초등학생', '반도체 업계 전문가', '일반 직장인'"
    )


# ── 재작성 프롬프트 ──
# article: 게시글 원문
# audience: 대상 독자
REWRITE_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "당신은 콘텐츠 재작성 전문가입니다.\n"
            "원문의 핵심 사실(숫자, 고유명사)은 반드시 유지하면서,\n"
            "대상 독자가 이해하기 가장 쉬운 문체와 어휘로 재작성합니다.",
        ),
        (
            "human",
            "다음 게시글을 '{audience}' 수준에 맞게 다시 작성해 주세요.\n\n"
            "[원문]\n{article}",
        ),
    ]
)

_rewrite_chain = REWRITE_PROMPT | _llm | _parser


@tool(args_schema=RewriteInput)
def rewrite_for_audience(article: str, audience: str) -> str:
    """게시글을 대상 독자층에 맞게 재작성합니다.
    '~이 이해하기 쉽게 바꿔줘', '~대상으로 다시 써줘' 같은 요청에 사용합니다
    """
    return _rewrite_chain.invoke({"article": article, "audience": audience})


# ── Agent에 전달할 Tool 묶음 ──
POST_TOOLS = [summarize_post, analyze_sentiment, rewrite_for_audience]  # ➍
