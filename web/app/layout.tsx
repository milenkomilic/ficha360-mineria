import type { ReactNode } from "react";
import "./globals.css";

export const metadata = {
  title: "Ficha 360° de Cumplimiento por Faena",
  description: "Información pública y verificable por faena minera, con su fuente.",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="es">
      <body>
        <header className="top">
          <a href="/">Ficha 360°</a>
          <span>Datos públicos · cada dato cita su fuente</span>
        </header>
        <main>{children}</main>
      </body>
    </html>
  );
}
