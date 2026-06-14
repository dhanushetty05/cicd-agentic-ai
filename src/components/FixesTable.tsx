import { CheckCircle2, XCircle, FileCode2, Hash, AlertCircle } from "lucide-react";
import type { Fix, BugType } from "@/types/agent";

interface Props {
  fixes: Fix[];
}

const BUG_TYPE_COLORS: Record<BugType, { bg: string; text: string; icon: string }> = {
  LINTING: { bg: "bg-blue-500/10", text: "text-blue-400", icon: "🔍" },
  SYNTAX: { bg: "bg-orange-500/10", text: "text-orange-400", icon: "⚠️" },
  LOGIC: { bg: "bg-purple-500/10", text: "text-purple-400", icon: "🧩" },
  TYPE_ERROR: { bg: "bg-yellow-500/10", text: "text-yellow-400", icon: "🔤" },
  IMPORT: { bg: "bg-cyan-500/10", text: "text-cyan-400", icon: "📦" },
  INDENTATION: { bg: "bg-pink-500/10", text: "text-pink-400", icon: "↹" },
};

export default function FixesTable({ fixes }: Props) {
  if (fixes.length === 0) {
    return (
      <div className="rounded-2xl bg-slate-800/30 border border-slate-700/50 backdrop-blur-sm p-12 text-center">
        <div className="w-16 h-16 rounded-2xl bg-slate-700/30 border border-slate-600/50 flex items-center justify-center mx-auto mb-4">
          <AlertCircle className="w-8 h-8 text-slate-500" />
        </div>
        <h3 className="text-lg font-semibold text-white mb-2">No Issues Detected</h3>
        <p className="text-sm text-slate-400">
          The repository appears to be clean with no fixable issues found.
        </p>
      </div>
    );
  }

  return (
    <div className="rounded-2xl bg-slate-800/30 border border-slate-700/50 backdrop-blur-sm overflow-hidden">
      {/* Header */}
      <div className="px-6 py-5 border-b border-slate-700/50 bg-gradient-to-r from-slate-800/50 to-transparent">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-emerald-500/20 to-cyan-500/20 border border-emerald-500/30 flex items-center justify-center">
              <FileCode2 className="w-5 h-5 text-emerald-400" />
            </div>
            <div>
              <h2 className="text-lg font-semibold text-white">Fixes Applied</h2>
              <p className="text-sm text-slate-400">{fixes.length} issue{fixes.length !== 1 ? 's' : ''} detected and processed</p>
            </div>
          </div>

          {/* Stats */}
          <div className="hidden sm:flex items-center gap-4">
            <div className="flex items-center gap-2 px-3 py-1.5 rounded-lg bg-emerald-500/10 border border-emerald-500/20">
              <CheckCircle2 className="w-4 h-4 text-emerald-400" />
              <span className="text-sm font-medium text-emerald-400">
                {fixes.filter(f => f.status === "Fixed").length} Fixed
              </span>
            </div>
            <div className="flex items-center gap-2 px-3 py-1.5 rounded-lg bg-red-500/10 border border-red-500/20">
              <XCircle className="w-4 h-4 text-red-400" />
              <span className="text-sm font-medium text-red-400">
                {fixes.filter(f => f.status === "Failed").length} Failed
              </span>
            </div>
          </div>
        </div>
      </div>

      {/* Desktop Table */}
      <div className="hidden md:block overflow-x-auto">
        <table className="w-full">
          <thead>
            <tr className="border-b border-slate-700/50 bg-slate-800/20">
              <th className="px-6 py-4 text-left text-xs font-semibold text-slate-400 uppercase tracking-wider">
                File
              </th>
              <th className="px-6 py-4 text-left text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Bug Type
              </th>
              <th className="px-6 py-4 text-left text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Line
              </th>
              <th className="px-6 py-4 text-left text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Commit Message
              </th>
              <th className="px-6 py-4 text-left text-xs font-semibold text-slate-400 uppercase tracking-wider">
                Status
              </th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-700/30">
            {fixes.map((fix, index) => {
              const bugColors = BUG_TYPE_COLORS[fix.bug_type];
              const isFixed = fix.status === "Fixed";
              return (
                <tr
                  key={index}
                  className="hover:bg-slate-700/20 transition-colors"
                >
                  <td className="px-6 py-4">
                    <div className="flex items-center gap-2">
                      <FileCode2 className="w-4 h-4 text-slate-500 flex-shrink-0" />
                      <span className="text-sm font-mono text-slate-300 truncate max-w-[200px]">
                        {fix.file}
                      </span>
                    </div>
                  </td>
                  <td className="px-6 py-4">
                    <span
                      className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold border ${bugColors.bg} ${bugColors.text} border-${bugColors.text.replace('text-', '')}/20`}
                    >
                      <span>{bugColors.icon}</span>
                      {fix.bug_type}
                    </span>
                  </td>
                  <td className="px-6 py-4">
                    <div className="flex items-center gap-1.5">
                      <Hash className="w-3.5 h-3.5 text-slate-500" />
                      <span className="text-sm font-mono text-slate-400">{fix.line}</span>
                    </div>
                  </td>
                  <td className="px-6 py-4 max-w-md">
                    <span className="text-sm text-slate-400 truncate block">
                      {fix.commit_message}
                    </span>
                  </td>
                  <td className="px-6 py-4">
                    <div
                      className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold ${
                        isFixed
                          ? "bg-emerald-500/10 text-emerald-400 border border-emerald-500/20"
                          : "bg-red-500/10 text-red-400 border border-red-500/20"
                      }`}
                    >
                      {isFixed ? (
                        <CheckCircle2 className="w-3.5 h-3.5" />
                      ) : (
                        <XCircle className="w-3.5 h-3.5" />
                      )}
                      {fix.status}
                    </div>
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>

      {/* Mobile Cards */}
      <div className="md:hidden p-4 space-y-3">
        {fixes.map((fix, index) => {
          const bugColors = BUG_TYPE_COLORS[fix.bug_type];
          const isFixed = fix.status === "Fixed";
          return (
            <div
              key={index}
              className="p-4 rounded-xl bg-slate-700/20 border border-slate-600/30 hover:border-slate-600/50 transition-colors"
            >
              <div className="flex items-start justify-between mb-3">
                <div className="flex items-center gap-2 flex-1 min-w-0">
                  <FileCode2 className="w-4 h-4 text-slate-500 flex-shrink-0" />
                  <span className="text-sm font-mono text-slate-300 truncate">
                    {fix.file}
                  </span>
                </div>
                <div
                  className={`inline-flex items-center gap-1 px-2 py-1 rounded-lg text-xs font-semibold flex-shrink-0 ml-2 ${
                    isFixed
                      ? "bg-emerald-500/10 text-emerald-400 border border-emerald-500/20"
                      : "bg-red-500/10 text-red-400 border border-red-500/20"
                  }`}
                >
                  {isFixed ? <CheckCircle2 className="w-3 h-3" /> : <XCircle className="w-3 h-3" />}
                  {fix.status}
                </div>
              </div>
              
              <div className="flex items-center gap-3 mb-2">
                <span
                  className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg text-xs font-semibold ${bugColors.bg} ${bugColors.text}`}
                >
                  <span>{bugColors.icon}</span>
                  {fix.bug_type}
                </span>
                <div className="flex items-center gap-1">
                  <Hash className="w-3 h-3 text-slate-500" />
                  <span className="text-xs font-mono text-slate-400">Line {fix.line}</span>
                </div>
              </div>
              
              <p className="text-xs text-slate-500 truncate">{fix.commit_message}</p>
            </div>
          );
        })}
      </div>
    </div>
  );
}
