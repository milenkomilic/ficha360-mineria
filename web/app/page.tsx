import { searchFaenas } from "../lib/api";

const STEPS = [
  { t: "Fuentes públicas", d: "SNIFA (SMA) hoy; Sernageomin y DGA después", state: "Hoy" },
  { t: "Una ficha por faena", d: "RCA, fiscalizaciones y sanciones con su fuente", state: "Hoy" },
  { t: "Comparar y alertar", d: "Faenas entre sí y avisos de cambios", state: "Planificado" },
  { t: "Asistente que cita", d: "Responde solo con lo que está en las fuentes", state: "Planificado" },
];

export default async function Home({ searchParams }: { searchParams: Promise<{ q?: string }> }) {
  const { q } = await searchParams;
  const query = (q ?? "").trim();
  const results = await searchFaenas(query);

  return (
    <>
      <section className="hero landing">
        <h1>Todo lo público sobre una faena minera, en un solo lugar</h1>
        <p className="lead">
          Reúne lo que hoy está repartido entre varios portales del Estado y muestra, para cada dato, de dónde viene.
        </p>
        <form action="/" method="get" role="search">
          <input type="search" name="q" defaultValue={query} placeholder="Busca una faena, por ejemplo «centinela»" aria-label="Nombre de la faena" />
          <button type="submit">Buscar</button>
        </form>
      </section>

      <h2>{query ? `Resultados para «${query}»` : "Faenas en la plataforma"}</h2>
      {results.length === 0 && <p>No se encontraron faenas para «{query}».</p>}
      <div className="grid">
        {results.map((f) => (
          <a className="tile" key={f.id} href={`/faenas/${f.id}`}>
            <strong>{f.name}</strong>
            <span className="muted">{f.region}</span>
            <span className="go">Ver ficha 360° →</span>
          </a>
        ))}
      </div>

      <h2>Cómo funciona</h2>
      <ol className="flow">
        {STEPS.map((s, i) => (
          <li key={s.t}>
            <span className="step">{i + 1}</span>
            <strong>{s.t}</strong>
            <span className="muted">{s.d}</span>
            <span className={s.state === "Hoy" ? "chip ok" : "chip plan"}>{s.state}</span>
          </li>
        ))}
      </ol>
      <p className="muted">Datos de demostración: Minera Centinela, desde fuentes oficiales públicas. Los comparativos, las alertas y el asistente están planificados.</p>
    </>
  );
}
