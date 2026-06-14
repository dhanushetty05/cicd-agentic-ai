import { CheckCircle2, XCircle, GitBranch, Clock, Activity } from "lucide-react";
import type { TimelineEntry } from "@/types/agent";

interface Props {
  timeline: TimelineEntry[];
  totalIterations?: number;
}

export default function CICDTimeline({ timeline, totalIterations = 5 }: Props) {
  const formatTimestamp = (ts: string) => {
    try {
      return new Date(ts).toLocaleTimeString([], {
        hour: "2-digit",
        minute: "2-digit",
        second: "2-digit",
      });
    } catch {
      return ts;
    }
  };

  const passedCount = timeline.filter((t) => t.status === "PASS").length;
  const failedCount = timeline.filter((t) => t.status === "FAIL").length;

  return (
    <div className="rounded-2xl bg-slate-800/30 border border-slate-700/50 backdrop-blur-sm overflow-hidden">
      {/* Header */}
      <div className="px-6 py-5 border-b border-slate-700/50 bg-gradient-to-r from-slate-800/50 to-transparent">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-blue-500/20 to-purple-500/20 border border-blue-500/30 flex items-center justify-center">
              <Activity className="w-5 h-5 text-blue-400" />
            </div>
            <div>
              <h2 className="text-lg font-semibold text-white">CI/CD Timeline</h2>
              <p className="text-sm text-slate-400">Iteration-by-iteration execution log</p>
            </div>
          </div>

          {/* Summary Stats */}
          <div className="hidden sm:flex items-center gap-3">
            <div className="flex items-center gap-2 px-3 py-1.5 rounded-lg bg-emerald-500/10 border border-emerald-500/20">
              <CheckCircle2 className="w-4 h-4 text-emerald-400" />
              <span className="text-sm font-medium text-emerald-400">{passedCount} passed</span>
            </div>
            <div className="flex items-center gap-2 px-3 py-1.5 rounded-lg bg-red-500/10 border border-red-500/20">
              <XCircle className="w-4 h-4 text-red-400" />
              <span className="text-sm font-medium text-red-400">{failedCount} failed</span>
            </div>
          </div>
        </div>
      </div>

      {/* Timeline Content */}
      <div className="p-6">
        <div className="relative">
          {/* Vertical connecting line */}
          <div className="absolute left-[22px] top-6 bottom-6 w-0.5 bg-gradient-to-b from-slate-600 via-slate-700 to-slate-600" />

          <div className="space-y-6">
            {timeline.map((entry, index) => {
              const isPassed = entry.status === "PASS";
              const isLast = index === timeline.length - 1;

              return (
                <div key={entry.iteration} className="relative flex items-start gap-5">
                  {/* Status Icon */}
                  <div className="relative z-10 flex-shrink-0">
                    <div
                      className={`w-11 h-11 rounded-xl border-2 flex items-center justify-center transition-all ${
                        isPassed
                          ? "bg-gradient-to-br from-emerald-500/20 to-emerald-600/20 border-emerald-500/50 shadow-lg shadow-emerald-500/20"
                          : "bg-gradient-to-br from-red-500/20 to-red-600/20 border-red-500/50 shadow-lg shadow-red-500/20"
                      }`}
                    >
                      {isPassed ? (
                        <CheckCircle2 className="w-5 h-5 text-emerald-400" />
                      ) : (
                        <XCircle className="w-5 h-5 text-red-400" />
                      )}
                    </div>
                    {!isLast && (
                      <div className="absolute top-11 left-1/2 -translate-x-1/2 w-px h-6 bg-slate-700" />
                    )}
                  </div>

                  {/* Content Card */}
                  <div className="flex-1 min-w-0">
                    <div
                      className={`p-4 rounded-xl border transition-all ${
                        isPassed
                          ? "bg-emerald-500/5 border-emerald-500/20 hover:border-emerald-500/30"
                          : "bg-red-500/5 border-red-500/20 hover:border-red-500/30"
                      }`}
                    >
                      {/* Header */}
                      <div className="flex items-center justify-between mb-3">
                        <div className="flex items-center gap-3">
                          <span className="text-base font-bold text-white">
                            Iteration {entry.iteration}
                          </span>
                          <span
                            className={`px-2.5 py-1 rounded-lg text-xs font-semibold ${
                              isPassed
                                ? "bg-emerald-500/10 text-emerald-400 border border-emerald-500/20"
                                : "bg-red-500/10 text-red-400 border border-red-500/20"
                            }`}
                          >
                            {entry.status}
                          </span>
                        </div>

                        {/* Iteration counter */}
                        <div className="flex items-center gap-2 px-2.5 py-1 rounded-lg bg-slate-700/30 border border-slate-600/30">
                          <GitBranch className="w-3.5 h-3.5 text-slate-400" />
                          <span className="text-xs font-mono text-slate-400">
                            {entry.iteration}/{totalIterations}
                          </span>
                        </div>
                      </div>

                      {/* Timestamp */}
                      <div className="flex items-center gap-2 mb-3">
                        <Clock className="w-3.5 h-3.5 text-slate-500" />
                        <span className="text-xs font-mono text-slate-400">
                          {formatTimestamp(entry.timestamp)}
                        </span>
                      </div>

                      {/* Progress Bar */}
                      <div className="flex gap-1.5">
                        {Array.from({ length: totalIterations }).map((_, i) => (
                          <div
                            key={i}
                            className={`h-1.5 flex-1 rounded-full transition-all ${
                              i < entry.iteration
                                ? isPassed && i === entry.iteration - 1
                                  ? "bg-gradient-to-r from-emerald-500 to-emerald-400 shadow-sm shadow-emerald-500/50"
                                  : "bg-gradient-to-r from-red-500 to-red-400"
                                : "bg-slate-700/50"
                            }`}
                          />
                        ))}
                      </div>
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        {/* Footer Summary */}
        <div className="mt-6 pt-6 border-t border-slate-700/50 flex items-center justify-between">
          <div className="flex items-center gap-4">
            <div className="flex items-center gap-2">
              <div className="w-2 h-2 rounded-full bg-emerald-400" />
              <span className="text-sm text-slate-400">{passedCount} passed</span>
            </div>
            <div className="flex items-center gap-2">
              <div className="w-2 h-2 rounded-full bg-red-400" />
              <span className="text-sm text-slate-400">{failedCount} failed</span>
            </div>
          </div>
          <span className="text-sm text-slate-500">
            Max retries: {totalIterations}
          </span>
        </div>
      </div>
    </div>
  );
}
