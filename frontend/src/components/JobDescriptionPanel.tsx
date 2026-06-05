import { Loader2, Search } from "lucide-react";

interface JobDescriptionPanelProps {
  value: string;
  topK: number;
  loading: boolean;
  onChange: (value: string) => void;
  onTopKChange: (value: number) => void;
  onSubmit: () => void;
}

export function JobDescriptionPanel({
  value,
  topK,
  loading,
  onChange,
  onTopKChange,
  onSubmit
}: JobDescriptionPanelProps) {
  return (
    <section className="rounded-[32px] border border-slate-800/80 bg-slate-950/80 p-6 shadow-soft sm:p-8">
      <div className="flex flex-col gap-4">
        <div>
          <p className="text-sm uppercase tracking-[0.24em] text-slate-500">
            Job Description
          </p>

          <h2 className="mt-2 text-2xl font-semibold text-white">
            Paste your position details
          </h2>

          <p className="mt-2 text-slate-400">
            Provide role context, must-have skills, experience expectations,
            and location preferences.
          </p>
        </div>

        <textarea
          className="min-h-[220px] w-full resize-none rounded-3xl border border-slate-800/90 bg-slate-900/90 px-4 py-4 text-sm leading-6 text-slate-100 placeholder:text-slate-500 focus:border-brand-500 focus:ring-2 focus:ring-brand-500/20"
          placeholder="Paste Job Description here..."
          value={value}
          onChange={(event) => onChange(event.target.value)}
        />

        <div className="grid gap-4 sm:grid-cols-[1fr_auto] sm:items-end">
          <div className="rounded-3xl border border-slate-800/80 bg-slate-900/90 p-4">
            <label className="block text-sm font-medium text-slate-300">
              Top Candidates
            </label>

            <select
              className="mt-2 w-full rounded-2xl border border-slate-700/90 bg-slate-950/90 px-4 py-3 text-slate-100 outline-none transition focus:border-brand-500"
              value={topK}
              onChange={(event) =>
                onTopKChange(Number(event.target.value))
              }
            >
              {Array.from({ length: 10 }, (_, i) => i + 1).map(
                (option) => (
                  <option key={option} value={option}>
                    Top {option}
                  </option>
                )
              )}
            </select>

            <p className="mt-2 text-xs text-slate-500">
              Select how many candidates should be returned.
            </p>
          </div>

          <button
            type="button"
            onClick={onSubmit}
            disabled={loading}
            className="inline-flex items-center justify-center gap-3 rounded-3xl bg-brand-500 px-6 py-4 text-sm font-semibold text-white transition hover:bg-brand-400 disabled:cursor-not-allowed disabled:opacity-60"
          >
            {loading ? (
              <>
                <Loader2 className="h-5 w-5 animate-spin" />
                Matching Candidates...
              </>
            ) : (
              <>
                <Search className="h-5 w-5" />
                Match Candidates
              </>
            )}
          </button>
        </div>

        <div className="rounded-3xl border border-slate-800/80 bg-slate-900/90 p-4 text-sm text-slate-400">
          Pro Tip: Include target location, required skills, experience range,
          and technology stack in the JD for more accurate AI matching.
        </div>
      </div>
    </section>
  );
}