from pydantic import BaseModel, Field


class AnalyzeRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=10,
        max_length=5000,
        description="에이전트에 전달할 사용자 요청(글 원문 + 분석 지시)",
    )


class AnalyzeResponse(BaseModel):
    answer: str = Field(
        ..., 
        description="에이전트의 최종 답변"
    )
