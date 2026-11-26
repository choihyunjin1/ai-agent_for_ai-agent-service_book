from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_core.messages import AIMessage, ToolMessage

from src.tools import POST_TOOLS

load_dotenv()

# 시스템 프롬프트 정의
SYSTEM_PROMPT = (
    "당신은 게시글 분석 전문 AI 에이전트입니다.\n"
    "사용자 요청에 따라 summarize_post, analyze_sentiment, \n"
    "rewrite_for_audience Tool을 적절히 조합해 사용하세요.\n"
    "복수 작업을 요청하면 필요한 Tool을 모두 사용하고 \n"
    "결과를 통합해 답변하세요."
    "Tool 결과를 바로 출력하세요.\n"
    "'~했습니다', '~해드립니다' 같은 서두 설명 없이 결과만 출력합니다."
)


# 에이전트 생성
def create_post_agent():
    """게시글 분석 에이전트를 생성합니다."""
    return create_agent(
        model=ChatOpenAI(model="gpt-4o-mini", temperature=0),
        tools=POST_TOOLS,
        system_prompt=SYSTEM_PROMPT,
    )


# 스트리밍 실행
def run_agent(agent, user_message: str) -> str:
    """스트리밍으로 에이전트를 실행합니다."""
    print(f"\n사용자: {user_message[:60]}...")
    print("─" * 50)
    final_answer = ""
    for chunk in agent.stream(
        {"messages": [{"role": "user", "content": user_message}]},
        stream_mode="updates",
    ):
        for state in chunk.values():
            for msg in state.get("messages", []):
                # Tool 선택 단계
                if hasattr(msg, "tool_calls") and msg.tool_calls:
                    for tc in msg.tool_calls:
                        print(f"Tool 선택: {tc['name']}")
                # Tool 실행 결과
                elif isinstance(msg, ToolMessage):
                    print(f"Tool 완료: {str(msg.content)[:50]}...")
                # 최종 답변 생성
                elif (
                    isinstance(msg, AIMessage)
                    and isinstance(msg.content, str)
                    and not msg.tool_calls
                ):
                    final_answer = msg.content
                    print(f"\n최종 답변:\n{msg.content}")
    return final_answer


if __name__ == "__main__":
    agent = create_post_agent()
    article = (
        "국내 반도체 기업 A사가 차세대 AI 가속기 칩 개발에 성공했다."
        "연산 속도 3배 향상과 전력 40% 절감을 동시에 달성했으며,"
        "내년 상반기 양산을 목표로 하고 있다."
    )
    # 시나리오 1 요약 — summarize_post 선택
    run_agent(agent, f"다음 게시글을 요약해줘.\n{article}")
    # 시나리오 2 감성 분석 — analyze_sentiment 선택
    run_agent(agent, f"이 글 논조가 어때?\n{article}")
    # 시나리오 3 복합 요청 — 두 Tool 연속 선택
    run_agent(agent, f"요약하고 초등학생용으로 재작성해줘.\n{article}")
