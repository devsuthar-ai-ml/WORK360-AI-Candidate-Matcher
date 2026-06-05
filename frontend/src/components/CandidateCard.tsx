import type { CandidateMatch } from "../types";

interface CandidateCardProps {
  candidate: CandidateMatch;
}

function getConfidenceStyles(confidence: string) {
  switch (confidence) {
    case "High":
      return "bg-emerald-500/15 text-emerald-300";
    case "Medium":
      return "bg-amber-500/15 text-amber-300";
    default:
      return "bg-rose-500/15 text-rose-300";
  }
}

export function CandidateCard({ candidate }: CandidateCardProps) {
  const confidenceStyles = getConfidenceStyles(candidate.confidence);
  const scoreWidth = Math.min(Math.max(candidate.final_score, 0), 100);

  return (
    <article className="overflow-hidden rounded-[28px] border border-slate-800/90 bg-slate-950/90 p-6 shadow-soft">
      <div className="flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between">
        <div className="space-y-3">
          <div className="flex flex-wrap items-center gap-3">
            <h3 className="text-xl font-semibold text-white">{candidate.name}</h3>
            <span className={`rounded-full px-3 py-1 text-sm font-medium ${confidenceStyles}`}>
              {candidate.confidence}
            </span>
          </div>
          <p className="text-slate-400">{candidate.role} · {candidate.location}</p>
          <p className="text-sm text-slate-500">{candidate.email}</p>
        </div>

        <div className="shrink-0 text-right">
          <p className="text-sm uppercase tracking-[0.24em] text-slate-500">Final score</p>
          <p className="mt-2 text-4xl font-semibold text-white">{candidate.final_score.toFixed(1)}%</p>
        </div>
      </div>

      <div className="mt-5 space-y-5">
        <div className="rounded-3xl bg-slate-900/90 p-4">
          <div className="flex items-center justify-between text-sm text-slate-400">
            <span>Score progress</span>
            <span className="font-semibold text-slate-100">{scoreWidth.toFixed(0)}%</span>
          </div>
          <div className="mt-3 h-3 overflow-hidden rounded-full bg-slate-800">
            <div className="h-full rounded-full bg-brand-500" style={{ width: `${scoreWidth}%` }} />
          </div>
        </div>

        <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">
          {[
            { label: "Semantic", value: candidate.semantic_score },
            { label: "Skill", value: candidate.skill_score },
            { label: "Experience", value: candidate.experience_score },
            { label: "Location", value: candidate.location_score }
          ].map((metric) => (
            <div key={metric.label} className="rounded-3xl bg-slate-900/90 p-4">
              <p className="text-sm uppercase tracking-[0.2em] text-slate-500">{metric.label}</p>
              <p className="mt-3 text-xl font-semibold text-white">{metric.value.toFixed(0)}%</p>
            </div>
          ))}
        </div>

        <div className="grid gap-4 lg:grid-cols-2">
          <div className="rounded-3xl bg-slate-900/90 p-4">
            <p className="text-sm uppercase tracking-[0.24em] text-slate-500">Matched skills</p>
            <div className="mt-3 flex flex-wrap gap-2">
              {candidate.matched_skills.length > 0 ? (
                candidate.matched_skills.map((skill) => (
                  <span key={skill} className="rounded-full border border-emerald-500/20 bg-emerald-500/10 px-3 py-1 text-sm text-emerald-200">
                    {skill}
                  </span>
                ))
              ) : (
                <span className="text-slate-500">None</span>
              )}
            </div>
          </div>
          <div className="rounded-3xl bg-slate-900/90 p-4">
            <p className="text-sm uppercase tracking-[0.24em] text-slate-500">Missing skills</p>
            <div className="mt-3 flex flex-wrap gap-2">
              {candidate.missing_skills.length > 0 ? (
                candidate.missing_skills.map((skill) => (
                  <span key={skill} className="rounded-full border border-rose-500/20 bg-rose-500/10 px-3 py-1 text-sm text-rose-200">
                    {skill}
                  </span>
                ))
              ) : (
                <span className="text-slate-500">None</span>
              )}
            </div>
          </div>
        </div>

        <div className="rounded-3xl bg-slate-900/90 p-4 text-slate-300">
          <p className="text-sm uppercase tracking-[0.24em] text-slate-500">Rationale</p>
          <p className="mt-3 text-sm leading-6 text-slate-200">{candidate.rationale}</p>
        </div>
      </div>
    </article>
  );
}
