import { useMemo, useState } from "react";
import { ArrowRight, Sparkles, ShieldCheck, Search } from "lucide-react";
import { matchCandidates } from "./services/api";
import { CandidateMatch, MatchResponse } from "./types";
import { CandidateCard } from "./components/CandidateCard";
import { EmptyState } from "./components/EmptyState";
import { ErrorState } from "./components/ErrorState";
import { HeroSection } from "./components/HeroSection";
import { JDSummaryCard } from "./components/JDSummaryCard";
import { JobDescriptionPanel } from "./components/JobDescriptionPanel";
import { LoadingSkeleton } from "./components/LoadingSkeleton";

function App() {
  const [jobDescription, setJobDescription] = useState("");
  const [topK, setTopK] = useState(3);
  const [result, setResult] = useState<MatchResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const hasRunSearch = useMemo(
    () => Boolean(result || error),
    [result, error]
  );

  const handleSubmit = async () => {
    if (!jobDescription.trim()) {
      setError("Please enter a job description before matching candidates.");
      return;
    }

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await matchCandidates(jobDescription.trim(), topK);
      setResult(response);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Unable to reach the matching API."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100">
      <div className="mx-auto max-w-7xl px-4 py-6 sm:px-6 lg:px-8">
        <div className="rounded-[32px] border border-slate-800/80 bg-slate-900/80 p-6 shadow-soft backdrop-blur-xl sm:p-8">
          <header className="mb-10 flex flex-col gap-6 lg:flex-row lg:items-center lg:justify-between">
            <div>
              <div className="inline-flex items-center gap-3 rounded-full border border-slate-700/80 bg-slate-800/80 px-4 py-2 text-sm text-slate-300">
                <Sparkles className="h-4 w-4 text-brand-500" />
                AI Powered Recruitment Platform
              </div>
              <h1 className="mt-4 text-3xl font-semibold tracking-tight text-white sm:text-4xl">
                WORK360 Candidate Matcher
              </h1>
              <p className="mt-3 max-w-2xl text-slate-400 sm:text-lg">
                Convert job descriptions into recruiter-ready candidate match insights with predictive AI ranking and explainability.
              </p>
            </div>
            <div className="flex items-center gap-4 rounded-3xl border border-slate-800/80 bg-slate-950/80 px-5 py-4 text-slate-300 shadow-soft">
              <ShieldCheck className="h-6 w-6 text-emerald-400" />
              <div>
                <p className="text-sm uppercase tracking-[0.24em] text-slate-500">Enterprise-grade</p>
                <p className="font-semibold text-white">Secure candidate screening</p>
              </div>
            </div>
          </header>

          <div className="grid gap-10 xl:grid-cols-[1.2fr_0.8fr]">
            <div className="space-y-8">
              <HeroSection />
              <JobDescriptionPanel
                value={jobDescription}
                onChange={setJobDescription}
                topK={topK}
                onTopKChange={setTopK}
                onSubmit={handleSubmit}
                loading={loading}
              />
            </div>

            <aside className="space-y-6">
              <div className="rounded-3xl border border-slate-800/80 bg-slate-950/80 p-6 shadow-soft">
                <h2 className="text-lg font-semibold text-white">Recruiter workflow</h2>
                <p className="mt-3 text-slate-400">
                  Paste any job description, set candidate depth, and let WORK360 surface ranked, explainable matches in seconds.
                </p>
                <div className="mt-6 grid gap-4 rounded-3xl bg-slate-900/80 p-4 text-sm text-slate-300">
                  <div className="flex items-center justify-between border-b border-slate-800/80 pb-4">
                    <span>Fast AI matching</span>
                    <span className="rounded-full bg-brand-500/10 px-3 py-1 text-brand-200">Optimized</span>
                  </div>
                  <div className="flex items-center justify-between">
                    <span>Structured JD extraction</span>
                    <span className="text-slate-300">Role, skills, location & range</span>
                  </div>
                  <div className="flex items-center justify-between">
                    <span>Explainable ranking</span>
                    <span className="text-slate-300">Confidence + rationale</span>
                  </div>
                </div>
              </div>

              <div className="rounded-3xl border border-slate-800/80 bg-slate-950/80 p-6 shadow-soft">
                <div className="flex items-center justify-between text-slate-300">
                  <span className="text-sm uppercase tracking-[0.24em]">Quick tip</span>
                  <ArrowRight className="h-4 w-4 text-brand-400" />
                </div>
                <p className="mt-4 text-slate-400">
                  Effective JD examples mention the role, must-have skills, experience expectations, and target location. This helps WORK360 return cleaner candidate insights.
                </p>
              </div>
            </aside>
          </div>

          <section className="mt-12 space-y-6">
            {error ? (
              <ErrorState message={error} />
            ) : loading ? (
              <LoadingSkeleton />
            ) : result ? (
              <div className="space-y-8">
                <div className="grid gap-6 xl:grid-cols-[1fr_1.4fr]">
                  <JDSummaryCard summary={result.jd_summary} />
                  <div className="rounded-3xl border border-slate-800/80 bg-slate-950/80 p-6 shadow-soft">
                    <div className="flex items-center justify-between gap-4">
                      <div>
                        <p className="text-sm uppercase tracking-[0.24em] text-slate-500">Search outcome</p>
                        <h2 className="mt-2 text-2xl font-semibold text-white">{result.matches.length} candidate match{result.matches.length === 1 ? "" : "es"}</h2>
                      </div>
                      <div className="rounded-2xl bg-slate-900/80 px-4 py-3 text-sm text-slate-300">
                        {result.processing_time} · {result.candidates_evaluated} evaluated
                      </div>
                    </div>

                    <div className="mt-6 space-y-4">
                      {result.matches.map((candidate) => (
                        <CandidateCard key={candidate.id} candidate={candidate} />
                      ))}
                    </div>
                  </div>
                </div>
              </div>
            ) : (
              <EmptyState />
            )}
          </section>
        </div>
      </div>
    </div>
  );
}

export default App;
