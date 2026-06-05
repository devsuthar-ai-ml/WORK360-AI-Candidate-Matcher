export function HeroSection() {
  return (
    <section className="rounded-[32px] border border-slate-800/80 bg-slate-950/80 p-8 shadow-soft">
      <div className="space-y-5">
        <div className="inline-flex items-center gap-3 rounded-full bg-brand-500/10 px-4 py-2 text-sm text-brand-200">
          <span className="font-semibold">WORK360 AI</span>
          <span className="text-slate-400">Recruitment matchmaking optimized for speed and clarity.</span>
        </div>
        <div className="space-y-4">
          <h2 className="text-3xl font-semibold tracking-tight text-white sm:text-4xl">
            Find the Best Candidates Using AI
          </h2>
          <p className="max-w-3xl text-slate-400 sm:text-lg">
            Turn any job description into ranked candidate recommendations, with structured JD extraction, scoring, and recruiter-ready rationale.
          </p>
        </div>
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
          <div className="rounded-3xl bg-slate-900/90 p-5 shadow-soft">
            <p className="text-sm uppercase tracking-[0.26em] text-slate-500">Outcome</p>
            <p className="mt-3 text-xl font-semibold text-white">Faster candidate shortlists</p>
          </div>
          <div className="rounded-3xl bg-slate-900/90 p-5 shadow-soft">
            <p className="text-sm uppercase tracking-[0.26em] text-slate-500">Impact</p>
            <p className="mt-3 text-xl font-semibold text-white">More confident hiring decisions</p>
          </div>
        </div>
      </div>
    </section>
  );
}
