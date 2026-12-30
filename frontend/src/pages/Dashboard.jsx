
import { useEffect, useState } from "react";
import API from "../services/api";

function Dashboard({ onLogout }) {
  const [history, setHistory] = useState([]);
  const [code, setCode] = useState(
    'def add_numbers(a, b):\n    return a + b\n\nprint(add_numbers(5, 10))'
  );
  const [result, setResult] = useState(null);
  const [aiResult, setAiResult] = useState(null);
  const [aiLoading, setAiLoading] = useState(false);


  const [loading, setLoading] = useState(true);
  const [analyzing, setAnalyzing] = useState(false);
  const [error, setError] = useState("");

  const fetchHistory = async () => {
    try {
      const response = await API.get("/history");
      setHistory(response.data.history || []);
      setError("");
    } catch (err) {
      setError("Unable to load review history.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchHistory();
  }, []);

    const pylintIssues = result?.pylint?.issues || [];
  const banditIssues = result?.bandit?.issues || [];

  const radonResults = result?.radon
    ? Object.values(result.radon).flat()
    : [];

  const complexity = radonResults[0]?.complexity ?? "N/A";
  const complexityRank = radonResults[0]?.rank ?? "N/A";

  const handleAnalyze = async () => {
    if (!code.trim()) {
      setError("Please enter Python code.");
      return;
    }

    setAnalyzing(true);
    setError("");
    setResult(null);

    try {
      const response = await API.post("/analyze", { code });
      setResult(response.data);
      await fetchHistory();
    } catch (err) {
      setError(
        err.response?.data?.message || "Code analysis failed."
      );
    } finally {
      setAnalyzing(false);
    }
  };

  const handleAIReview = async () => {
  if (!code.trim()) {
    setError("Please enter Python code.");
    return;
  }

  setAiLoading(true);
  setAiResult(null);
  setError("");

  try {
    const response = await API.post("/ai/review", { code });
    setAiResult(response.data);
  } catch (err) {
    setError(
      err.response?.data?.message || "AI code review failed."
    );
  } finally {
    setAiLoading(false);
  }
};

  return (
    <div className="min-h-screen bg-slate-100 p-8">
      <div className="max-w-5xl mx-auto">

        <div className="flex justify-between items-center mb-8">
          <div>
            <h1 className="text-3xl font-bold text-slate-800">
              AI Code Review Assistant
            </h1>
            <p className="text-slate-600 mt-2">
              Welcome to your Dashboard!
            </p>
          </div>

          <button
            onClick={onLogout}
            className="bg-red-600 text-white px-5 py-2 rounded-lg"
          >
            Logout
          </button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">

          <div className="bg-white p-6 rounded-xl shadow">
            <h2 className="text-xl font-semibold">Upload Code</h2>
            <p className="text-slate-600 mt-2">
              Submit Python code for analysis.
            </p>
          </div>

          <div className="bg-white p-6 rounded-xl shadow">
            <h2 className="text-xl font-semibold">AI Code Review</h2>
            <p className="text-slate-600 mt-2">
              Find bugs and improve code quality.
            </p>
          </div>

          <div className="bg-white p-6 rounded-xl shadow">
            <h2 className="text-xl font-semibold">Review History</h2>
            <p className="text-slate-600 mt-2">
              Total reviews: {history.length}
            </p>
          </div>

        </div>

        <div className="mt-8 bg-white p-6 rounded-xl shadow">
          <h2 className="text-2xl font-bold mb-4">
            Python Code Analysis
          </h2>

          <input
  type="file"
  accept=".py"
  onChange={(e) => {
    const file = e.target.files[0];

    if (file) {
      const reader = new FileReader();

      reader.onload = (event) => {
        setCode(event.target.result);
        setResult(null);
        setAiResult(null);
      };

      reader.readAsText(file);
    }
  }}
  className="mb-4 block w-full border border-slate-300 rounded-lg p-3"
/>

          <textarea
            value={code}
            onChange={(e) => setCode(e.target.value)}
            rows="12"
            className="w-full border border-slate-300 rounded-lg p-4 font-mono text-sm"
            placeholder="Paste your Python code here..."
          />

          <button
            onClick={handleAnalyze}
            disabled={analyzing}
            className="mt-4 bg-blue-600 text-white px-6 py-3 rounded-lg disabled:opacity-50"
          >
            {analyzing ? "Analyzing..." : "Analyze Code"}
          </button>

          <button
  onClick={handleAIReview}
  disabled={aiLoading}
  className="mt-4 ml-3 bg-purple-600 text-white px-6 py-3 rounded-lg disabled:opacity-50"
>
  {aiLoading ? "Reviewing..." : "AI Code Review"}
</button>

          {error && (
            <p className="text-red-600 mt-4">{error}</p>
          )}

          {result && (
  <div className="mt-6 space-y-5">
    <div className="flex justify-between items-center">
      <h3 className="text-xl font-bold text-slate-800">
        Analysis Results
      </h3>
      <span className="bg-green-100 text-green-700 px-3 py-1 rounded-full text-sm">
        Completed
      </span>
    </div>

    <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
      <div className="bg-blue-50 p-5 rounded-xl">
        <p className="text-slate-600">Complexity Score</p>
        <h2 className="text-3xl font-bold text-blue-700">
          {complexity}
        </h2>
        <p className="text-sm text-slate-500">
          Rank: {complexityRank}
        </p>
      </div>

      <div className="bg-orange-50 p-5 rounded-xl">
        <p className="text-slate-600">Code Quality Issues</p>
        <h2 className="text-3xl font-bold text-orange-600">
          {pylintIssues.length}
        </h2>
      </div>

      <div className="bg-green-50 p-5 rounded-xl">
        <p className="text-slate-600">Security Issues</p>
        <h2 className="text-3xl font-bold text-green-700">
          {banditIssues.length}
        </h2>
      </div>
    </div>

    <div className="bg-white border rounded-xl p-5">
      <h4 className="font-bold text-lg mb-4">Code Quality Findings</h4>

      {pylintIssues.length === 0 ? (
        <p className="text-green-600">No code quality issues found.</p>
      ) : (
        pylintIssues.map((issue, index) => (
          <div key={index} className="bg-orange-50 p-4 rounded-lg mb-3">
            <p className="font-semibold text-orange-700">
              {issue.message}
            </p>
            <p className="text-sm text-slate-600 mt-1">
              Line: {issue.line || "N/A"} | {issue.type}
            </p>
            <p className="text-sm text-slate-600">{issue.symbol}</p>
          </div>
        ))
      )}
    </div>

    <div className="bg-white border rounded-xl p-5">
      <h4 className="font-bold text-lg mb-4">Security Findings</h4>

      {banditIssues.length === 0 ? (
        <p className="text-green-600">No security issues found.</p>
      ) : (
        banditIssues.map((issue, index) => (
          <div key={index} className="bg-red-50 p-4 rounded-lg mb-3">
            <p className="font-semibold text-red-700">
              {issue.issue_text}
            </p>
            <p className="text-sm text-slate-600 mt-1">
              Severity: {issue.issue_severity} | Line: {issue.line_number || "N/A"}
            </p>
          </div>
        ))
      )}
    </div>
  </div>
)}

{aiResult && (
  <div className="mt-6 bg-purple-50 border border-purple-200 rounded-xl p-6">
    <div className="flex justify-between items-center mb-4">
      <h3 className="text-xl font-bold text-purple-800">
        AI Code Review Report
      </h3>

      <span className="bg-purple-100 text-purple-700 px-3 py-1 rounded-full text-sm">
        {aiResult.mode === "mock" ? "Demo Mode" : "AI Review"}
      </span>
    </div>

    <p className="text-slate-700 mb-4">
      {aiResult.summary || aiResult.review}
    </p>

    {aiResult.issues && (
      <div className="space-y-3">
        {aiResult.issues.map((issue, index) => (
          <div key={index} className="bg-white p-4 rounded-lg">
            <p className="font-bold text-red-600">
              {issue.severity}: {issue.issue}
            </p>
            <p className="text-slate-600 mt-2">
              {issue.explanation}
            </p>
            <p className="text-green-700 mt-2">
              Suggestion: {issue.suggestion}
            </p>
          </div>
        ))}
      </div>
    )}

    {aiResult.recommendations && (
      <div className="mt-5">
        <h4 className="font-bold mb-2">Recommendations</h4>
        <ul className="list-disc pl-6 space-y-2">
          {aiResult.recommendations.map((item, index) => (
            <li key={index} className="text-slate-700">
              {item}
            </li>
          ))}
        </ul>
      </div>
    )}

    {aiResult.mode === "mock" && (
      <p className="text-sm text-slate-500 mt-4">
        Demo review generated using mock mode. Real AI review requires an active API configuration.
      </p>
    )}
  </div>
)}

        </div>

        <div className="mt-8 bg-white p-6 rounded-xl shadow">
          <h2 className="text-2xl font-bold mb-4">
            Previous Code Reviews
          </h2>

          {loading && <p>Loading history...</p>}

          {error && <p className="text-red-600">{error}</p>}

          {!loading && history.length === 0 && (
            <p className="text-slate-500">
              No review history found.
            </p>
          )}

          <div className="space-y-4">
            {history.map((item) => (
              <div
                key={item.review_id}
                className="border border-slate-200 p-4 rounded-lg"
              >
                <h3 className="font-semibold text-lg">
                  {item.project_name}
                </h3>

                <p className="text-slate-600 mt-1">
                  {item.summary}
                </p>

                <p className="text-sm text-slate-500 mt-2">
                  Date: {new Date(item.created_at).toLocaleString()}
                </p>

                <p className="mt-2 font-medium">
                  Findings: {item.findings.length}
                </p>

                {item.findings.map((finding, index) => (
                  <div
                    key={index}
                    className="mt-3 bg-slate-50 p-3 rounded"
                  >
                    <p className="font-medium text-red-600">
                      {finding.severity}: {finding.issue}
                    </p>

                    <p className="text-sm text-slate-600">
                      Line: {finding.line_number || "N/A"}
                    </p>

                    <p className="text-sm text-slate-600">
                      {finding.suggestion}
                    </p>
                  </div>
                ))}
              </div>
            ))}
          </div>
        </div>

      </div>
    </div>
  );
}

export default Dashboard;
