import { notFound } from "next/navigation";
import { getFicha, getTimeline, type Fuente } from "../../../lib/api";

const TYPE_LABEL: Record<string, string> = {
  rca: "RCA",
  inspection: "Fiscalización",
  sanction_start: "Sancionatorio",
  sanction_end: "Sancionatorio",
};

function Source({ fuente }: { fuente: Fuente }) {
  return (
    <a href={fuente.url} target="_blank" rel="noopener noreferrer" title={`sha256 ${fuente.sha256}`}>
      fuente · {fuente.captured_at.slice(0, 10)}
    </a>
  );
}

export default async function FichaPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const ficha = await getFicha(id);
  if (!ficha) notFound();
  const timeline = await getTimeline(id);

  return (
    <>
      <p>
        <a href="/">← Buscar otra faena</a>
      </p>
      <h1>{ficha.faena.name}</h1>
      <p className="muted">
        {ficha.faena.region} · {ficha.faena.commodity ?? "sin categoría"} · Unidad fiscalizable SNIFA {ficha.faena.snifa_unit_id}
      </p>
      <div className="card" data-testid="summary">
        <strong>{ficha.rcas.length}</strong> RCA · <strong>{ficha.inspections.length}</strong> fiscalizaciones ·{" "}
        <strong>{ficha.proceedings.length}</strong> procedimiento(s) sancionatorio(s)
      </div>

      <h2>Procedimientos sancionatorios</h2>
      {ficha.proceedings.length === 0 && <p className="muted">Sin procedimientos registrados.</p>}
      {ficha.proceedings.map((p) => (
        <div className="card" key={p.expediente} data-testid="proceeding">
          <strong>{p.expediente}</strong> · {p.status}
          <div>
            Multa: {p.fine_utas ?? "s/d"} UTA {p.paid ? "(pagada)" : ""} · {p.started_on} → {p.ended_on ?? "en curso"}
          </div>
          {p.infringed_rcas.length > 0 && <div>RCA infringida(s): {p.infringed_rcas.join(", ")}</div>}
          <div className="muted">
            <Source fuente={p.fuente} />
          </div>
        </div>
      ))}

      <h2>Línea de tiempo</h2>
      <ol className="timeline" data-testid="timeline">
        {timeline.map((e, i) => (
          <li key={i} className={e.type}>
            <span className="badge">{TYPE_LABEL[e.type] ?? e.type}</span>
            <strong>{e.date.slice(0, 10)}</strong> {e.label} · <Source fuente={e.fuente} />
          </li>
        ))}
      </ol>

      <h2>Resoluciones de calificación ambiental</h2>
      <table>
        <thead>
          <tr>
            <th>RCA</th>
            <th>Proyecto</th>
            <th>Expediente SEIA</th>
            <th>Fuente</th>
          </tr>
        </thead>
        <tbody>
          {ficha.rcas.map((r) => (
            <tr key={r.rca}>
              <td>{r.rca}</td>
              <td>{r.name}</td>
              <td>{r.seia_expediente_id}</td>
              <td>
                <Source fuente={r.fuente} />
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </>
  );
}
