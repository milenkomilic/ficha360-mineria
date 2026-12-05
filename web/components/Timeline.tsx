import type { TimelineEvent } from "../lib/api";
import { formatDate } from "../lib/derive";

const COLORS: Record<string, string> = {
  rca: "var(--rca)",
  inspection: "var(--inspection)",
  sanction_start: "var(--sanction)",
  sanction_end: "var(--sanction)",
};
const LANES: Record<string, number> = { rca: 0, inspection: 1, sanction_start: 2, sanction_end: 2 };
const LANE_LABEL = ["RCA aprobadas", "Fiscalizaciones", "Sancionatorio"];

/** Horizontal, to-scale timeline: one lane per kind of event, hover for the detail. */
export default function Timeline({ events }: { events: TimelineEvent[] }) {
  if (events.length === 0) return null;
  const times = events.map((e) => Date.parse(e.date));
  const min = Math.min(...times);
  const max = Math.max(...times);
  const W = 900;
  const left = 110;
  const right = 20;
  const x = (t: number) => left + ((t - min) / Math.max(1, max - min)) * (W - left - right);
  const startYear = new Date(min).getUTCFullYear();
  const endYear = new Date(max).getUTCFullYear();
  const step = Math.max(1, Math.ceil((endYear - startYear) / 8));
  const ticks: number[] = [];
  for (let y = startYear; y <= endYear; y += step) ticks.push(y);
  const startSanction = events.find((e) => e.type === "sanction_start");
  const endSanction = events.find((e) => e.type === "sanction_end");

  return (
    <svg viewBox={`0 0 ${W} 190`} role="img" aria-label="Línea de tiempo de la faena a escala" className="chart" data-testid="timeline-svg">
      {LANE_LABEL.map((label, i) => (
        <g key={label}>
          <text x={0} y={40 + i * 44} className="axis">{label}</text>
          <line x1={left} x2={W - right} y1={36 + i * 44} y2={36 + i * 44} className="lane" />
        </g>
      ))}
      {startSanction && endSanction && (
        <rect
          x={x(Date.parse(startSanction.date))}
          y={36 + 2 * 44 - 7}
          width={Math.max(3, x(Date.parse(endSanction.date)) - x(Date.parse(startSanction.date)))}
          height={14}
          rx={7}
          className="sanction-bar"
        >
          <title>{`Sancionatorio: ${formatDate(startSanction.date)} → ${formatDate(endSanction.date)}`}</title>
        </rect>
      )}
      {events.map((e, i) => (
        <circle key={i} cx={x(Date.parse(e.date))} cy={36 + LANES[e.type] * 44} r={e.type === "rca" ? 5 : 6} fill={COLORS[e.type]} className="dot">
          <title>{`${formatDate(e.date)} · ${e.label}`}</title>
        </circle>
      ))}
      {ticks.map((y) => (
        <text key={y} x={x(Date.UTC(y, 0, 1))} y={176} textAnchor="middle" className="axis">
          {y}
        </text>
      ))}
    </svg>
  );
}
