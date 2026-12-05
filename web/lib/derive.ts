import type { Ficha, TimelineEvent } from "./api";

export type YearCount = { year: number; rca: number; inspection: number; sanction: number };

export function countByYear(events: TimelineEvent[]): YearCount[] {
  const years = new Map<number, YearCount>();
  for (const e of events) {
    const year = Number(e.date.slice(0, 4));
    const row = years.get(year) ?? { year, rca: 0, inspection: 0, sanction: 0 };
    if (e.type === "rca") row.rca += 1;
    else if (e.type === "inspection") row.inspection += 1;
    else row.sanction += 1;
    years.set(year, row);
  }
  return [...years.values()].sort((a, b) => a.year - b.year);
}

export function daysBetween(start: string, end: string): number {
  return Math.round((Date.parse(end) - Date.parse(start)) / 86_400_000);
}

export function formatDate(iso: string): string {
  const [y, m, d] = iso.slice(0, 10).split("-");
  const months = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"];
  return `${Number(d)} ${months[Number(m) - 1]} ${y}`;
}

export type Proceeding = Ficha["proceedings"][number];
