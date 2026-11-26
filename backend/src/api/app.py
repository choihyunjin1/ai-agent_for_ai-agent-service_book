import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware

from src.main import create_post_agent, run_agent
from src.api.schemas import AnalyzeRequest, AnalyzeResponse
from src.api.settings import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    # 앱 시작 시 실행
    app.state.agent = create_post_agent()
    yield
    # 앱 종료 시 실행
    # 정리 작업이 필요하면 코드를 여기에 추가


app = FastAPI(
    title="글 분석 API",
    version="1.0.0",
    description="AI 에이전트 기반 글 요약, 감성 분석, 재작성 API",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,  
    allow_methods=["*"],  
    allow_headers=["*"],  
)

@app.get("/health")
async def health():
    """서버 상태 확인 엔드포인트"""
    return {"status": "ok"}


@app.post("/api/analyze", response_model=AnalyzeResponse)
async def analyze(req: AnalyzeRequest, request: Request):
    """게시글 분석, 사용자의 요청에 따라 에이전트가 Tool 선택"""
    agent = request.app.state.agent
    try:
        answer = await asyncio.wait_for(  
            asyncio.to_thread(run_agent, agent, req.message),
            timeout=settings.agent_timeout,
        )
        if not answer:  
            raise HTTPException(
                status_code=500, detail="에이전트가 응답을 생성하지 못했습니다."
            )
        return AnalyzeResponse(answer=answer)
    except HTTPException:  
        raise
    except asyncio.TimeoutError:  
        raise HTTPException(
            status_code=504,
            detail="에이전트 응답 시간이 초과됐습니다. 잠시 후 다시 시도해 주세요.",
        )
    except Exception as e:  
        raise HTTPException(status_code=500, detail="분석 중 오류가 발생했습니다.")
