import type { JDStructured } from "../types";

interface JDSummaryCardProps {
  summary: JDStructured;
}

export function JDSummaryCard({ summary }: JDSummaryCardProps) {
  return (
    <section className="rounded-3xl border border-slate-800/80 bg-slate-950/80 p-6 shadow-soft">
      <div className="flex items-center justify-between gap-4">
        <div>
          <p className="text-sm uppercase tracking-[0.24em] text-slate-500">Job summary</p>
          <h2 className="mt-2 text-2xl font-semibold text-white">Extracted job details</h2>
        </div>
        <div className="rounded-2xl bg-slate-900/80 px-4 py-2 text-sm text-slate-300">
          Recommended overview
        </div>
      </div>

      <div className="mt-6 grid gap-4 sm:grid-cols-2">
        <div className="rounded-3xl bg-slate-900/90 p-5">
          <p className="text-sm uppercase tracking-[0.24em] text-slate-500">Role</p>
          <p className="mt-3 text-lg font-semibold text-white">{summary.role || "Not specified"}</p>
        </div>
        <div className="rounded-3xl bg-slate-900/90 p-5">
          <p className="text-sm uppercase tracking-[0.24em] text-slate-500">Location</p>
          <p className="mt-3 text-lg font-semibold text-white">{summary.location || "Any"}</p>
        </div>
        <div className="rounded-3xl bg-slate-900/90 p-5">
          <p className="text-sm uppercase tracking-[0.24em] text-slate-500">Experience range</p>
          <p className="mt-3 text-lg font-semibold text-white">
            {summary.experience_min} - {summary.experience_max} years
          </p>
        </div>
        <div className="rounded-3xl bg-slate-900/90 p-5">
          <p className="text-sm uppercase tracking-[0.24em] text-slate-500">Required skills</p>
          <div className="mt-3 flex flex-wrap gap-2">
            {summary.skills.length > 0 ? (
              summary.skills.map((skill) => (
                <span
                  key={skill}
                  className="rounded-full border border-slate-800/80 bg-slate-950/80 px-3 py-1 text-sm text-slate-200"
                >
                  {skill}
                </span>
              ))
            ) : (
              <span className="text-slate-500">No skills extracted</span>
            )}
          </div>
        </div>
      </div>
    </section>
  );
}
