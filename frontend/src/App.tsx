import { useState } from "react";
import { analyzePost } from "./api/analyze";
import InputForm from "./components/InputForm";
import ResultCard from "./components/ResultCard";

export default function App() {
  // 11.1.3절에서 설계한 5가지 상태
  const [article, setArticle] =
    useState(`이순신 장군은 조선 중기의 무신으로, 조선 역사에서 가장 위대한 장군 가운데 한 사람으로 평가받는다. 그는 1545년 서울에서 태어났으며, 어린 시절부터 학문과 무예를 함께 익혔다. 여러 어려움 끝에 무과에 급제한 뒤 군인으로 활동하며 뛰어난 능력을 인정받았다.

1592년 임진왜란이 일어나자 이순신 장군은 조선 수군을 이끌고 일본군에 맞서 싸웠다. 그는 철저한 준비와 뛰어난 전략으로 옥포 해전, 한산도 대첩 등 여러 전투에서 큰 승리를 거두었다. 특히 거북선을 활용한 전술은 매우 유명하며, 조선 수군의 사기를 높이는 데 큰 역할을 했다.

1597년에는 억울한 누명을 써 감옥에 갇히기도 했지만, 다시 삼도수군통제사로 임명되어 나라를 지키기 위해 싸웠다. 당시 조선 수군은 거의 무너진 상태였지만, 그는 단 12척의 배로 명량 해전에서 일본의 대군을 물리치는 놀라운 승리를 이루었다.

이순신 장군은 항상 백성과 나라를 먼저 생각하며 끝까지 책임을 다한 인물이었다. 그는 1598년 노량 해전에서 적과 싸우던 중 전사하였고, 마지막까지도 “싸움이 급하니 나의 죽음을 알리지 말라”라는 말을 남긴 것으로 전해진다. 오늘날에도 그는 용기와 애국심의 상징으로 많은 사람들에게 존경받고 있다.`);
  const [request, setRequest] = useState("");
  const [answer, setAnswer] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  // API 요청 처리 함수
  const handleSubmit = async () => {
    if (!article.trim() || !request.trim()) return;
    setLoading(true);
    setError(null);
    setAnswer(null);
    try {
      // 두 입력값을 하나의 message 문자열로 조합
      const message = `${request}\n\n[글]\n${article}`;
      const result = await analyzePost(message);
      setAnswer(result);
    } catch (e) {
      setError(e instanceof Error ? e.message : "분석 중 오류가 발생했습니다.");
    } finally {
      setLoading(false);
    }
  };
  return (
    <div className="min-h-screen bg-gray-50 px-4 py-10">
      <div className="mx-auto max-w-2xl space-y-6">
        <h1 className="text-2xl font-bold text-gray-900">
          글 분석 에이전트
        </h1>
        <InputForm
          article={article}
          request={request}
          loading={loading}
          onArticleChange={setArticle}
          onRequestChange={setRequest}
          onSubmit={handleSubmit}
        />
        <ResultCard answer={answer} loading={loading} error={error} />
      </div>
    </div>
  );
}
