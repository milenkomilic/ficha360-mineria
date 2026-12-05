# Validación rápida del producto (2026-12-05)

> **Resumen:** Tres pruebas: la data es delgada (144 unidades mineras y 19 sancionatorios), la licencia comercial no tiene respuesta e INZAI cubre el uso corporativo. Conclusión: no hay base para un producto de pago.

Prueba con tres criterios de término, definidos de antemano. Los números salen de los CSV oficiales de datos abiertos de SNIFA y se reproducen con `tools/analysis/snifa_antofagasta.py`.

## Prueba 1: ¿hay suficiente data? Resultado: delgada
| Medida (minería, Región de Antofagasta) | Valor |
|---|---|
| Unidades fiscalizables en Chile (todas las industrias) | 22.508 |
| Unidades mineras en Antofagasta | 144 (51 de minería metálica) |
| Con al menos una RCA | 135 (587 RCA en total) |
| Con fiscalizaciones | 57 (291 fiscalizaciones, 2019 a 2026) |
| Procedimientos sancionatorios | 19, en 17 unidades |
| Fichas "ricas" (5 o más RCA y 3 o más fiscalizaciones) | 17 |

- Los mayores casos: Minera Escondida con 10.000 UTA en un solo sancionatorio, y Minera Centinela con 809 UTA. Chuquicamata tiene 53 RCA y 69 fiscalizaciones.
- **Lectura:** la data es real y suficiente para una demostración con 17 faenas. Es poca para un producto de pago: 19 sanciones en una región no sostienen alertas ni comparativos con peso.
- Cargar las 144 unidades es posible (los CSV traen también latitud y longitud), pero no cambia el panorama.

## Prueba 2: ¿se puede vender legalmente? Resultado: sin respuesta
Las consultas al SEA y a la SMA no se han enviado (las envía el usuario). Sin respuesta escrita, el uso comercial sigue sin resolver. El SEA exige permiso escrito para copiar su contenido con fines comerciales, y SNIFA no declara licencia.

## Prueba 3: ¿INZAI ya cubre esta vista? Resultado: en gran parte, sí
Según su propia página (https://inzai.cl/soluciones/, leída el 2026-12-05):
- **PIA:** busca y analiza documentos del SEIA, consulta antecedentes y sanciones en SNIFA, extrae compromisos y riesgos de archivos que sube el cliente, y funciona como conector en ChatGPT y Microsoft Copilot.
- **SIGSA:** centraliza el seguimiento de los compromisos de las RCA, tiene mapas interactivos, análisis de documentos con IA, calendarios críticos y alertas automáticas.
- No publican precios ni clientes.

Además, el propio SEA lanzó un buscador con IA y un comparador en su e-SEIA 2.0 (noticias en sea.gob.cl), que es una alternativa gratuita para parte de lo que se quería ofrecer.

**Diferencia que queda en pie (SUPUESTO, sin validar):** INZAI sirve a una empresa para gestionar *su propio* cumplimiento. Esta ficha compara *a todas las faenas entre sí*, con datos 100% públicos. Podría servir a otros públicos (analistas de inversión o ESG, aseguradoras, periodistas, comunidades), pero no hay evidencia de que paguen.

## Veredicto
| Criterio de término | Resultado |
|---|---|
| La ficha de 30 faenas no aporta más que SNIFA | Casi: 17 fichas ricas, pero el valor extra es el comparativo, aún no construido |
| La licencia comercial no se confirma | Sin respuesta (no enviada) |
| INZAI cubre esta vista | **Sí, en el uso corporativo (SIGSA y PIA)** |

**Conclusión:** como producto de pago para mineras o consultoras, no hay base hoy. No se justifica seguir invirtiendo en esa dirección. Como portafolio y aprendizaje, ya es sólido. La única apuesta comercial que queda abierta es el **comparador sectorial para públicos externos a la empresa**, y requiere validar antes de escribir más código (ver T-042).
