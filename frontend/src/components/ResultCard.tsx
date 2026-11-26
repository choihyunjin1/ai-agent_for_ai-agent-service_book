interface ResultCardProps {
  answer: string | null;
  loading: boolean;
  error: string | null;
}

export default function ResultCard({
  answer,
  loading,
  error,
}: ResultCardProps) {
  return (
    <div className="min-h-40 rounded-lg border border-gray-200 bg-white p-6">
      {/* 로딩 중 */}
      {loading && (
        <div className="flex items-center gap-3 text-gray-500">
          <svg
            className="h-5 w-5 animate-spin text-blue-600"
            xmlns="http://www.w3.org/2000/svg"
            fill="none"
            viewBox="0 0 24 24"
          >
            <circle
              className="opacity-25"
              cx="12"
              cy="12"
              r="10"
              stroke="currentColor"
              strokeWidth="4"
            />
            <path
              className="opacity-75"
              fill="currentColor"
              d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"
            />
          </svg>
          <span className="text-sm">에이전트가 분석 중입니다.</span>
        </div>
      )}
      {/* 오류 */}
      {!loading && error && <p className="text-sm text-red-600">{error}</p>}
      {/* 분석 결과 */}
      {!loading && !error && answer && (
        <p className="whitespace-pre-wrap text-sm leading-relaxed text-gray-800">
          {answer}
        </p>
      )}
      {/* 초기 상태 */}
      {!loading && !error && !answer && (
        <p className="text-sm text-gray-400">
          글을 입력하고 분석하기 버튼을 클릭하면 결과가 여기에 표시됩니다.
        </p>
      )}
    </div>
  );
}
