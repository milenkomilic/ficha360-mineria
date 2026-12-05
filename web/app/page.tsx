import { searchFaenas } from "../lib/api";

export default async function Home({ searchParams }: { searchParams: Promise<{ q?: string }> }) {
  const { q } = await searchParams;
  const query = (q ?? "").trim();
  const results = query.length >= 2 ? await searchFaenas(query) : [];

  return (
    <>
      <h1>Buscar faena</h1>
      <p className="muted">Escribe el nombre de una faena minera (por ejemplo, «centinela»).</p>
      <form action="/" method="get" role="search">
        <input type="search" name="q" defaultValue={query} placeholder="Nombre de la faena" aria-label="Nombre de la faena" minLength={2} required />
        <button type="submit">Buscar</button>
      </form>
      {query.length >= 2 && results.length === 0 && <p>No se encontraron faenas para «{query}».</p>}
      {results.map((f) => (
        <div className="card" key={f.id}>
          <a href={`/faenas/${f.id}`}>
            <strong>{f.name}</strong>
          </a>
          <div className="muted">{f.region}</div>
        </div>
      ))}
    </>
  );
}
