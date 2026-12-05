import type { YearCount } from "../lib/derive";

/** Stacked bars per year: how many RCA and inspections each year. */
export default function YearBars({ rows }: { rows: YearCount[] }) {
  if (rows.length === 0) return null;
  const years = rows.map((r) => r.year);
  const first = Math.min(...years);
  const last = Math.max(...years);
  const slots = last - first + 1;
  const byYear = new Map(rows.map((r) => [r.year, r]));
  const peak = Math.max(...rows.map((r) => r.rca + r.inspection + r.sanction));
  const W = 900;
  const H = 150;
  const bw = Math.min(26, (W - 40) / slots - 3);
  const unit = (H - 30) / peak;

  return (
    <svg viewBox={`0 0 ${W} ${H + 24}`} role="img" aria-label="Actividad por año" className="chart" data-testid="year-bars">
      {Array.from({ length: slots }, (_, i) => {
        const year = first + i;
        const r = byYear.get(year);
        const x = 20 + i * ((W - 40) / slots);
        let y = H;
        const parts = r
          ? [
              { n: r.rca, cls: "bar-rca", label: "RCA" },
              { n: r.inspection, cls: "bar-inspection", label: "fiscalizaciones" },
              { n: r.sanction, cls: "bar-sanction", label: "hitos de sancionatorio" },
            ]
          : [];
        return (
          <g key={year}>
            {parts.map((p) => {
              if (p.n === 0) return null;
              const h = p.n * unit;
              y -= h;
              return (
                <rect key={p.label} x={x} y={y} width={bw} height={h} rx={3} className={p.cls}>
                  <title>{`${year}: ${p.n} ${p.label}`}</title>
                </rect>
              );
            })}
            {(year - first) % Math.max(1, Math.ceil(slots / 12)) === 0 && (
              <text x={x + bw / 2} y={H + 16} textAnchor="middle" className="axis">{year}</text>
            )}
          </g>
        );
      })}
    </svg>
  );
}
