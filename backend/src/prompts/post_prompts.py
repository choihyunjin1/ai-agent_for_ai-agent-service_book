from langchain_core.prompts import ChatPromptTemplate

# ── 글 요약 프롬프트 ──
# article: 게시글 원문
# language: 출력 언어
SUMMARY_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "당신은 전문 콘텐츠 에디터입니다.\n"
            "핵심 사실만 간결하게 전달하며, 주관적 표현은 사용하지 않습니다.",
        ),
        (
            "human",
            "다음 게시글을 {language}로 핵심만 정리해서 3줄로 요약해 주세요.\n\n"
            "[게시글 원문]\n{article}",
        ),
    ]
)

# language를 한국어로 미리 고정한 프롬프트
SUMMARY_KO_PROMPT = SUMMARY_PROMPT.partial(language="한국어")

# ── 감성 분석 프롬프트 ──
# article: 게시글 원문
SENTIMENT_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "당신은 미디어 감성 분석 전문가입니다.\n"
            "반드시 JSON 형식으로만 응답하세요. 다른 텍스트는 포함하지 마세요.",
        ),
        (
            "human",
            "게시글을 분석해 다음 JSON 구조로만 응답하세요.\n"
            '{{"sentiment":"긍정/부정/중립",'
            '"score":0.0~1.0,'
            '"reason":"판단근거"}}\n\n'
            "[게시글 원문]\n{article}",
        ),
    ]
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
