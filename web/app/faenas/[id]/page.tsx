import { notFound } from "next/navigation";
import FineStory from "../../../components/FineStory";
import Timeline from "../../../components/Timeline";
import YearBars from "../../../components/YearBars";
import { getFicha, getTimeline, type Fuente } from "../../../lib/api";
import { countByYear } from "../../../lib/derive";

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
  const years = countByYear(timeline);
  const totalFine = ficha.proceedings.reduce((sum, p) => sum + (p.fine_utas ?? 0), 0);
  const unpaid = ficha.proceedings.filter((p) => p.paid === false).length;

  return (
    <>
      <p>
        <a href="/">← Buscar otra faena</a>
      </p>
      <section className="hero">
        <div className="muted">{ficha.faena.region} · {ficha.faena.commodity ?? "sin categoría"} · SNIFA {ficha.faena.snifa_unit_id}</div>
        <h1>{ficha.faena.name}</h1>
        <div className="stats" data-testid="summary">
          <div className="stat"><span className="num rca">{ficha.rcas.length}</span><span>RCA aprobadas</span></div>
          <div className="stat"><span className="num inspection">{ficha.inspections.length}</span><span>fiscalizaciones</span></div>
          <div className="stat"><span className="num sanction">{ficha.proceedings.length}</span><span>procedimiento(s) sancionatorio(s)</span></div>
          <div className="stat"><span className="num sanction">{totalFine.toLocaleString("es-CL")}</span><span>UTA en multas{unpaid ? ` (${unpaid} sin pagar)` : " (todas pagadas)"}</span></div>
        </div>
      </section>

      <h2>Su historia, a escala</h2>
      <p className="muted">Cada punto es un hecho real con su fuente: pasa el cursor para ver el detalle.</p>
      <div className="panel"><Timeline events={timeline} /></div>

      <h2>Actividad por año</h2>
      <div className="panel">
        <YearBars rows={years} />
        <div className="legend"><span className="k rca" />RCA <span className="k inspection" />Fiscalizaciones <span className="k sanction" />Sancionatorio</div>
      </div>

      <h2>La historia de la multa</h2>
      {ficha.proceedings.length === 0 && <p className="muted">Sin procedimientos registrados.</p>}
      {ficha.proceedings.map((p) => (
        <div key={p.expediente} data-testid="proceeding">
          <FineStory p={p} />
        </div>
      ))}

      <h2>Línea de tiempo detallada</h2>
      <ol className="timeline" data-testid="timeline">
        {timeline.map((e, i) => (
          <li key={i} className={e.type}>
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
