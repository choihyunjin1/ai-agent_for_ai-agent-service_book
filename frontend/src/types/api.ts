/** POST /api/analyze 요청 데이터 */
export interface AnalyzeRequest {
  message: string;
}
/** POST /api/analyze 응답 데이터 */
export interface AnalyzeResponse {
  answer: string;
}
/** FastAPI 오류 응답 데이터 */
export interface ApiError {
  detail: string;
}
