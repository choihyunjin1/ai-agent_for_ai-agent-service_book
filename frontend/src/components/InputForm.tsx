interface InputFormProps {
  article: string;
  request: string;
  loading: boolean;
  onArticleChange: (value: string) => void;
  onRequestChange: (value: string) => void;
  onSubmit: () => void;
}

export default function InputForm({
  article,
  request,
  loading,
  onArticleChange,
  onRequestChange,
  onSubmit,
}: InputFormProps) {
  // 두 입력 중 하나라도 비어 있거나 로딩 중이면 버튼 비활성화
  const disabled = loading || !article.trim() || !request.trim();
  return (
    <div className="space-y-4">
      {/* 글 입력 */}
      <div>
        <label className="mb-1 block text-sm font-medium text-gray-700">
          글 원문
        </label>
        <textarea
          value={article}
          onChange={(e) => onArticleChange(e.target.value)}
          placeholder="글을 여기에 붙여 넣으세요."
          rows={8}
          disabled={loading}
          className="w-full resize-none rounded-lg border border-gray-300 p-3 text-sm
                     focus:outline-none focus:ring-2 focus:ring-blue-500
                     disabled:bg-gray-50"
        />
      </div>
      {/* 요청 입력 + 버튼 */}
      <div className="flex gap-3">
        <input
          type="text"
          value={request}
          onChange={(e) => onRequestChange(e.target.value)}
          placeholder="예: 요약해줘/감성 분석해줘/초등학생용으로 재작성해줘"
          disabled={loading}
          className="flex-1 rounded-lg border border-gray-300 px-3 py-2 text-sm
                     focus:outline-none focus:ring-2 focus:ring-blue-500
                     disabled:bg-gray-50"
        />
        <button
          type="button"
          onClick={onSubmit}
          disabled={disabled}
          className="rounded-lg bg-blue-600 px-6 py-2 text-sm font-medium
                     text-white transition-colors hover:bg-blue-700
                     disabled:cursor-not-allowed disabled:opacity-50"
        >
          {loading ? "분석 중..." : "분석하기"}
        </button>
      </div>
    </div>
  );
}
