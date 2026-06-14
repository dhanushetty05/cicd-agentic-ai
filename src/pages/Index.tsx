import { useAgent } from "@/context/AgentContext";
import Header from "@/components/Header";
import InputSection from "@/components/InputSection";
import RunSummaryCard from "@/components/RunSummaryCard";
import ScorePanel from "@/components/ScorePanel";
import FixesTable from "@/components/FixesTable";
import CICDTimeline from "@/components/CICDTimeline";
import { RefreshCw, Download, Sparkles, Zap, Shield, Cpu } from "lucide-react";

export default function Index() {
  const { result, resetResult, isLoading } = useAgent();

  const handleDownload = () => {
    if (!result) return;
    const blob = new Blob([JSON.stringify(result, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "results.json";
    a.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950 relative overflow-hidden">
      {/* Animated background effects */}
      <div className="fixed inset-0 pointer-events-none">
        {/* Gradient orbs */}
        <div className="absolute top-0 left-1/4 w-[500px] h-[500px] bg-gradient-to-r from-blue-500/20 to-cyan-500/20 rounded-full blur-3xl animate-pulse" />
        <div className="absolute bottom-1/4 right-1/4 w-[400px] h-[400px] bg-gradient-to-r from-purple-500/20 to-pink-500/20 rounded-full blur-3xl animate-pulse delay-1000" />
        <div className="absolute top-1/2 left-1/2 w-[300px] h-[300px] bg-gradient-to-r from-emerald-500/10 to-teal-500/10 rounded-full blur-3xl animate-pulse delay-2000" />
        
        {/* Grid pattern */}
        <div className="absolute inset-0 bg-[linear-gradient(rgba(255,255,255,0.02)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.02)_1px,transparent_1px)] bg-[size:50px_50px]" />
      </div>

      <Header />

      <main className="relative max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        {/* Hero Section */}
        <div className="text-center mb-16 animate-fade-in-up">
          {/* Status badge */}
          <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-gradient-to-r from-emerald-500/10 to-cyan-500/10 border border-emerald-500/20 backdrop-blur-sm mb-6 shadow-lg shadow-emerald-500/5">
            <div className="relative">
              <div className="w-2 h-2 rounded-full bg-emerald-400 animate-ping absolute" />
              <div className="w-2 h-2 rounded-full bg-emerald-400" />
            </div>
            <span className="text-xs font-semibold text-emerald-400 tracking-wide">AUTONOMOUS MULTI-AGENT SYSTEM</span>
          </div>

          {/* Main title */}
          <h1 className="text-5xl sm:text-6xl lg:text-7xl font-bold mb-6 bg-gradient-to-r from-white via-blue-100 to-cyan-200 bg-clip-text text-transparent leading-tight">
            CI/CD Healing Agent
          </h1>

          {/* Subtitle */}
          <p className="text-lg sm:text-xl text-slate-400 max-w-3xl mx-auto mb-8 leading-relaxed">
            Autonomous AI-powered pipeline that detects, classifies, and fixes code failures automatically.
            <br />
            <span className="text-slate-500">No human intervention required.</span>
          </p>

          {/* Feature pills */}
          <div className="flex flex-wrap items-center justify-center gap-3 mb-8">
            <div className="flex items-center gap-2 px-4 py-2 rounded-full bg-slate-800/50 border border-slate-700/50 backdrop-blur-sm">
              <Zap className="w-4 h-4 text-yellow-400" />
              <span className="text-sm text-slate-300">Real-time Analysis</span>
            </div>
            <div className="flex items-center gap-2 px-4 py-2 rounded-full bg-slate-800/50 border border-slate-700/50 backdrop-blur-sm">
              <Sparkles className="w-4 h-4 text-purple-400" />
              <span className="text-sm text-slate-300">AI-Powered Fixes</span>
            </div>
            <div className="flex items-center gap-2 px-4 py-2 rounded-full bg-slate-800/50 border border-slate-700/50 backdrop-blur-sm">
              <Shield className="w-4 h-4 text-emerald-400" />
              <span className="text-sm text-slate-300">Automated Testing</span>
            </div>
            <div className="flex items-center gap-2 px-4 py-2 rounded-full bg-slate-800/50 border border-slate-700/50 backdrop-blur-sm">
              <Cpu className="w-4 h-4 text-cyan-400" />
              <span className="text-sm text-slate-300">Multi-Agent System</span>
            </div>
          </div>
        </div>

        {/* Input Section */}
        <div className="mb-12 animate-fade-in-up delay-100">
          <InputSection />
        </div>

        {/* Results Section */}
        {result && !isLoading && (
          <div className="space-y-8 animate-fade-in-up delay-200">
            {/* Results Header */}
            <div className="flex items-center justify-between p-6 rounded-2xl bg-gradient-to-r from-slate-800/50 to-slate-800/30 border border-slate-700/50 backdrop-blur-sm">
              <div className="flex items-center gap-3">
                <div className="relative">
                  <div className="w-3 h-3 rounded-full bg-emerald-400 animate-ping absolute" />
                  <div className="w-3 h-3 rounded-full bg-emerald-400" />
                </div>
                <div>
                  <h2 className="text-lg font-semibold text-white">Pipeline Complete</h2>
                  <p className="text-sm text-slate-400">Analysis finished successfully</p>
                </div>
              </div>
              <div className="flex items-center gap-3">
                <button
                  onClick={handleDownload}
                  className="flex items-center gap-2 px-4 py-2.5 rounded-xl bg-gradient-to-r from-blue-600 to-cyan-600 hover:from-blue-500 hover:to-cyan-500 text-white font-medium transition-all duration-200 shadow-lg shadow-blue-500/25 hover:shadow-blue-500/40 hover:scale-105"
                >
                  <Download className="w-4 h-4" />
                  <span className="text-sm">Download JSON</span>
                </button>
                <button
                  onClick={resetResult}
                  className="flex items-center gap-2 px-4 py-2.5 rounded-xl bg-slate-700/50 hover:bg-slate-700 border border-slate-600/50 text-slate-300 hover:text-white font-medium transition-all duration-200"
                >
                  <RefreshCw className="w-4 h-4" />
                  <span className="text-sm">Reset</span>
                </button>
              </div>
            </div>

            {/* Summary + Score Grid */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
              <RunSummaryCard result={result} />
              <ScorePanel score={result.score} iterationsUsed={result.iterations_used} />
            </div>

            {/* Fixes Table */}
            <FixesTable fixes={result.fixes} />

            {/* Timeline */}
            <CICDTimeline
              timeline={result.timeline}
              totalIterations={5}
            />

            {/* Raw JSON Viewer */}
            <details className="group rounded-2xl bg-slate-800/30 border border-slate-700/50 backdrop-blur-sm overflow-hidden">
              <summary className="px-6 py-4 cursor-pointer text-sm font-medium text-slate-300 hover:text-white transition-colors select-none flex items-center justify-between">
                <span className="flex items-center gap-2">
                  <span className="text-lg">📄</span>
                  View Raw JSON Output
                </span>
                <span className="text-xs text-slate-500 group-open:rotate-180 transition-transform">▼</span>
              </summary>
              <div className="px-6 pb-6">
                <pre className="text-xs font-mono text-emerald-400 bg-slate-950/50 rounded-xl p-6 overflow-x-auto border border-slate-800 max-h-96 overflow-y-auto">
                  {JSON.stringify(result, null, 2)}
                </pre>
              </div>
            </details>
          </div>
        )}

        {/* Empty State */}
        {!result && !isLoading && (
          <div className="text-center py-20 animate-fade-in-up delay-300">
            <div className="relative inline-block mb-6">
              <div className="absolute inset-0 bg-gradient-to-r from-blue-500/20 to-purple-500/20 rounded-3xl blur-2xl" />
              <div className="relative w-24 h-24 rounded-3xl bg-gradient-to-br from-slate-800 to-slate-900 border border-slate-700/50 flex items-center justify-center shadow-2xl">
                <span className="text-5xl">🤖</span>
              </div>
            </div>
            <h3 className="text-2xl font-bold text-white mb-3">Ready to Heal Your CI/CD</h3>
            <p className="text-slate-400 max-w-md mx-auto">
              Enter a GitHub repository URL above and let the autonomous agent analyze, detect, and fix issues automatically.
            </p>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="relative border-t border-slate-800/50 mt-20 py-8 backdrop-blur-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex flex-col sm:flex-row items-center justify-between gap-4">
            <p className="text-sm text-slate-500">
              CI/CD Healing Agent · Powered by AI · Built for Excellence
            </p>
            <div className="flex items-center gap-6 text-xs text-slate-600">
              <span>Autonomous</span>
              <span>·</span>
              <span>Multi-Agent</span>
              <span>·</span>
              <span>Real-time</span>
            </div>
          </div>
        </div>
      </footer>
    </div>
  );
}
