export function LoadingSkeleton() {
  return (
    <div className="space-y-6">
      <div className="rounded-3xl border border-slate-800/80 bg-slate-950/80 p-6 shadow-soft">
        <div className="h-5 w-40 rounded-full bg-slate-800/80" />
        <div className="mt-6 space-y-3">
          <div className="h-4 w-full rounded-full bg-slate-800/80" />
          <div className="h-4 w-5/6 rounded-full bg-slate-800/80" />
          <div className="h-4 w-3/4 rounded-full bg-slate-800/80" />
        </div>
      </div>
      {[1, 2].map((item) => (
        <div key={item} className="overflow-hidden rounded-[28px] border border-slate-800/90 bg-slate-950/90 p-6 shadow-soft">
          <div className="flex items-center justify-between gap-4">
            <div className="space-y-3">
              <div className="h-5 w-40 rounded-full bg-slate-800/80" />
              <div className="h-4 w-32 rounded-full bg-slate-800/80" />
            </div>
            <div className="h-9 w-24 rounded-full bg-slate-800/80" />
          </div>
          <div className="mt-5 space-y-3">
            <div className="h-4 w-full rounded-full bg-slate-800/80" />
            <div className="h-4 w-5/6 rounded-full bg-slate-800/80" />
          </div>
          <div className="mt-5 grid gap-3 sm:grid-cols-2 xl:grid-cols-4">
            <div className="h-20 rounded-3xl bg-slate-800/80" />
            <div className="h-20 rounded-3xl bg-slate-800/80" />
            <div className="h-20 rounded-3xl bg-slate-800/80" />
            <div className="h-20 rounded-3xl bg-slate-800/80" />
          </div>
        </div>
      ))}
    </div>
  );
}
