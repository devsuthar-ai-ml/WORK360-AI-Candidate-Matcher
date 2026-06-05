interface ErrorStateProps {
  message: string;
}

export function ErrorState({ message }: ErrorStateProps) {
  return (
    <div className="rounded-3xl border border-rose-500/30 bg-rose-500/5 p-8 text-slate-100 shadow-soft">
      <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
        <div>
          <p className="text-sm uppercase tracking-[0.28em] text-rose-300">Error</p>
          <h2 className="mt-2 text-2xl font-semibold text-white">Unable to complete the search</h2>
        </div>
      </div>
      <p className="mt-4 text-slate-300">{message}</p>
      <div className="mt-6 rounded-3xl bg-slate-900/90 p-4 text-sm text-slate-400">
        Check your backend connection and make sure the API is running at the configured URL.
      </div>
    </div>
  );
}
