import type { AnalyzeRequest, AnalyzeResponse, ApiError } from "../types/api";

// 환경 변수에서 API 주소 읽기
// 값이 없으면 개발용 기본 주소 사용
const API_BASE = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

/**
 * 글 분석 요청
 */
export async function analyzePost(message: string): Promise<string> {
  const body: AnalyzeRequest = { message };
  const res = await fetch(`${API_BASE}/api/analyze`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  // 오류 응답 처리
  if (!res.ok) {
    const err: ApiError = await res.json();
    throw new Error(err.detail ?? `서버 오류 (${res.status})`);
  }
  // 정상 응답 처리
  const data: AnalyzeResponse = await res.json();
  return data.answer;
}
