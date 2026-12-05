const API_URL = process.env.API_URL ?? "http://127.0.0.1:8000";

export type Fuente = { url: string; captured_at: string; sha256: string };

export type FaenaSummary = { id: number; name: string; region: string; snifa_unit_id: string | null };

export type Ficha = {
  faena: FaenaSummary & { commodity: string | null };
  rcas: { rca: string; name: string; seia_expediente_id: string; fuente: Fuente }[];
  inspections: { expediente: string; year: number | null; kind: string | null; fuente: Fuente }[];
  proceedings: {
    expediente: string;
    started_on: string | null;
    ended_on: string | null;
    status: string | null;
    fine_utas: number | null;
    paid: boolean | null;
    infringed_rcas: string[];
    fuente: Fuente;
  }[];
};

export type TimelineEvent = { date: string; type: string; label: string; fuente: Fuente };

async function get<T>(path: string): Promise<T | null> {
  const response = await fetch(`${API_URL}${path}`, { cache: "no-store" });
  if (response.status === 404) return null;
  if (!response.ok) throw new Error(`API ${response.status} on ${path}`);
  return (await response.json()) as T;
}

export const searchFaenas = (q: string) =>
  get<FaenaSummary[]>(`/faenas?q=${encodeURIComponent(q)}`).then((r) => r ?? []);
export const getFicha = (id: string) => get<Ficha>(`/faenas/${encodeURIComponent(id)}`);
export const getTimeline = (id: string) =>
  get<TimelineEvent[]>(`/faenas/${encodeURIComponent(id)}/timeline`).then((r) => r ?? []);
