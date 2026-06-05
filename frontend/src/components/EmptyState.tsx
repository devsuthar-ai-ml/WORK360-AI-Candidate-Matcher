export function EmptyState() {
  return (
    <div className="rounded-3xl border border-dashed border-slate-800/80 bg-slate-950/80 p-12 text-center text-slate-300 shadow-soft">
      <p className="text-sm uppercase tracking-[0.28em] text-slate-500">Ready to match</p>
      <h2 className="mt-4 text-3xl font-semibold text-white">Paste a job description to begin.</h2>
      <p className="mx-auto mt-4 max-w-2xl text-slate-400">
        WORK360 is ready to extract role details, compare candidates, and present explainable match scores in a clean recruiter dashboard.
      </p>
      <div className="mt-10 inline-flex items-center gap-3 rounded-full bg-slate-900/90 px-5 py-3 text-sm text-slate-300">
        <span className="h-2.5 w-2.5 rounded-full bg-brand-500" />
        No search has been performed yet.
      </div>
    </div>
  );
}
