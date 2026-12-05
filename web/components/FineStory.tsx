import type { Fuente } from "../lib/api";
import { daysBetween, formatDate, type Proceeding } from "../lib/derive";

function Source({ fuente }: { fuente: Fuente }) {
  return (
    <a href={fuente.url} target="_blank" rel="noopener noreferrer" title={`sha256 ${fuente.sha256}`}>
      fuente · {fuente.captured_at.slice(0, 10)}
    </a>
  );
}

/** The story of one sanction proceeding in four steps, using only fields that come from the source. */
export default function FineStory({ p }: { p: Proceeding }) {
  const days = p.started_on && p.ended_on ? daysBetween(p.started_on, p.ended_on) : null;
  const steps = [
    { k: "1", title: "Se formulan cargos", body: p.started_on ? formatDate(p.started_on) : "s/d" },
    {
      k: "2",
      title: "Qué se incumplió",
      body: p.infringed_rcas.length ? `RCA ${p.infringed_rcas.join(", ")}` : "sin RCA vinculada",
    },
    { k: "3", title: "Duración del proceso", body: days !== null ? `${days.toLocaleString("es-CL")} días` : "en curso" },
    {
      k: "4",
      title: "Resultado",
      body: `${p.status ?? "s/d"}${p.fine_utas !== null ? ` · ${p.fine_utas} UTA` : ""}${p.paid ? " · pagada" : ""}`,
    },
  ];
  return (
    <div className="story" data-testid="fine-story">
      <div className="story-head">
        <strong>{p.expediente}</strong> <span className="muted">· <Source fuente={p.fuente} /></span>
      </div>
      <ol>
        {steps.map((s) => (
          <li key={s.k}>
            <span className="step">{s.k}</span>
            <div>
              <div className="muted">{s.title}</div>
              <div className="big-sm">{s.body}</div>
            </div>
          </li>
        ))}
      </ol>
    </div>
  );
}
