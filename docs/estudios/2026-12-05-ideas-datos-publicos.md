# Estudio: ideas nuevas con datos públicos de Chile para un proyecto de portafolio

- **Fecha:** 2026-12-05
- **Objetivo:** encontrar algo que **no exista todavía**, hecho solo con datos públicos, que sirva como proyecto de portafolio y demuestre valor.
- **Regla heredada del cierre anterior:** nada se puntúa sin evidencia. Cada dato lleva su nivel de verificación.

> **Resumen:** se revisaron más de 15 fuentes públicas fuera del ámbito del proyecto anterior: satélites, sismos, relaves, royalty, lobby, accidentes, agua, aduanas, energía e inversión. Salen cinco ideas. La recomendada es el **Observatorio de relaves**: cruza los 839 depósitos de relaves con los sismos, la población aguas abajo y las imágenes satelitales, para responder qué relaves conviene vigilar y por qué. Es concreta, nueva en su combinación, socialmente relevante y alcanzable por una persona. Antes de programar falta la puerta 3: descargar los datos reales.

## 1. Cómo leer este estudio
Cada fuente tiene uno de estos niveles de verificación:

| Nivel | Significado |
|---|---|
| **V** | Verificado en una sesión anterior: se descargó y se contó |
| **B** | Encontrado en una búsqueda: la fuente existe, pero no se abrió el archivo |
| **S** | Supuesto: conocimiento general, sin verificar hoy |

## 2. Mapa de fuentes públicas
| # | Fuente | Qué trae | Formato | Nivel |
|---|---|---|---|---|
| F1 | **SNIFA (SMA), datos abiertos** | 22.508 unidades fiscalizables con coordenadas, 60.783 fiscalizaciones, 3.652 sancionatorios | CSV | V |
| F2 | **Sernageomin, Catastro Nacional de Relaves 2026** | 839 depósitos, con estado y descarga de datos geoespaciales ([nota](https://reporteminero.cl/noticia/noticias/2026/11/sernageomin-portal-geomin-plataforma-relaves-839-depositos)) | Geoespacial (formato por confirmar) | B (la URL de prensa dio 404) |
| F3 | **Imágenes satelitales Sentinel-1 y Sentinel-2 (Copernicus)** | Imagen óptica (10 m) y radar gratuitas, cada pocos días. El Estado ya las planificó para relaves abandonados ([Min. Minería, 2019](https://www.cepal.org/sites/default/files/events/files/2_eduardo_zuniga_min_mineria_politica_chilena_de_depositos_de_relaves.pdf)) | Imagen | B/S |
| F4 | **Polígonos de minería mundial** | Maus et al. 2022: 44.929 polígonos ([PANGAEA](https://doi.org/10.1594/PANGAEA.942325), [IIASA](https://iiasa.ac.at/news/aug-2022/new-dataset-sheds-light-on-global-impacts-of-mining)). Serie de tiempo de Xu et al. 2026: 74.726 polígonos ([ESSD](https://essd.copernicus.org/articles/18/6293/2026/)) | Vectorial | B |
| F5 | **Centro Sismológico Nacional** | Sismos de magnitud mayor a 3,7, con visor de eventos ([U. de Chile](https://uchile.cl/noticias/229813/u-de-chile-presenta-web-del-centro-sismologico-con-datos-en-linea), [visor](https://evtdb.csn.uchile.cl/station/R21M)). Alternativa global: el catálogo del USGS (S) | Web; descarga masiva por confirmar | B |
| F6 | **Royalty minero (Ley 21.591)** | Transferencias por comuna; en abril de 2026, $113.268 millones a 308 comunas ([MCH](https://www.mch.cl/tgr-transfiere-113-287-millones-a-comunas-beneficiadas-con-fondos-asociados-al-royalty/), [BCN, estadísticas](https://www.bcn.cl/siit/estadisticasterritoriales/tema?id=302), [CESCO](https://cesco.cl/wp-content/uploads/2026/08/2026-08-04-Informe_Distribucion-del-Royalty_RPI.pdf)) | Informes y estadísticas | B |
| F7 | **InfoLobby (Consejo para la Transparencia)** | 673.403 audiencias registradas, con datos abiertos enlazados ([OCDE](https://www.oecd.org/es/publications/la-regulacion-del-lobby-y-de-la-influencia-en-chile_2b5b18b8-es/full-report/component-6.html)) | Datos abiertos | B |
| F8 | **Accidentabilidad minera (Sernageomin)** | Cierre 2025: 2.250 accidentados y 20 fallecidos ([PDF oficial](https://www.sernageomin.cl/wp-content/uploads/2026/06/Estadisticas-Trimestrales-2025-Cierre-Ano.pdf)) | PDF | B |
| F9 | **DGA: monitoreo de extracciones efectivas** | Caudales y niveles reportados por los titulares de derechos ([DGA](https://dga.mop.gob.cl/uploads/sites/13/2024/08/PREGUNTAS-FRECUENTES-AGUAS-SUBTERRANEAS.pdf)) | Sistema; publicación abierta por confirmar | B |
| F10 | **Cochilco: cartera de inversión 2025–2034** | US$104.549 millones en proyectos, con anexo de proyectos ([informe](https://www.cochilco.cl/web/download/1004/2025/15198/informe-cartera-de-proyectos-de-inversion-minera-en-chile-2025-2034.pdf)) | PDF | B |
| F11 | **Aduanas** | Importaciones y exportaciones mensuales por código arancelario ([Aduanas](https://www.aduana.cl/importaciones-por-codigo-arancelario/aduana/2018-12-14/094441.html)) | Excel | B |
| F12 | **Boletín Oficial de Minería** | Actos legales del sector: 26.858 publicaciones en 2024 ([Diario Oficial](https://www.diariooficial.interior.gob.cl/assets/informes/IAM-BOM.pdf)) | Publicaciones | B |
| F13 | **CNE / Coordinador Eléctrico** | Costos marginales por barra ([CNE](https://www.cne.cl/wp-content/uploads/2025/12/RMensual_v202512.pdf)) | PDF; API sin confirmar | B |
| F14 | **Censo 2024 (INE)** | Población por zona, para medir quién vive cerca | Datos por zona | S |

## 3. Cinco ideas, explicadas

### Idea 1: Observatorio de relaves (recomendada)
- **Qué es:** un mapa y un ranking de los relaves del país que responde **qué relaves conviene vigilar y por qué**.
- **Una pregunta que responde:** "¿Cuántas personas viven aguas abajo de un relave activo, en una zona con sismos fuertes, y si ese relave creció o acumuló agua en el último año?"
- **Qué cruza:**
  - catastro de relaves (F2): ubicación, estado y tamaño;
  - sismos (F5): frecuencia y magnitud cerca de cada relave;
  - población (F14): cuánta gente hay río abajo;
  - satélite (F3): si la laguna del relave crece o se seca;
  - SNIFA (F1): si la faena dueña tiene sanciones.
- **Por qué no existe así:** Sernageomin publica el catastro y el mapa, pero sin cruzarlo con exposición de personas ni con cambios satelitales. Hay tesis que usan radar satelital en relaves puntuales ([U. de Chile](https://repositorio.uchile.cl/handle/2250/199834)), pero no un ranking público y nacional. **Hay que confirmarlo en la puerta 2.**
- **Qué demuestra en un portafolio:** datos geoespaciales, cruce de fuentes, satélite, un índice explicable y una visualización con impacto social.
- **Dificultad:** media. Son 839 registros (manejable). El satélite es la parte más exigente.
- **Riesgos:** que el catastro no se pueda descargar, y que un índice de riesgo se lea como acusación. Se mitiga explicando bien el método y mostrando "exposición", no "peligro".

### Idea 2: La huella minera vista desde el espacio
- **Qué es:** medir mes a mes cuánto crece cada faena (rajos, botaderos, pozas de evaporación del litio) con imágenes satelitales, y compararlo con lo autorizado.
- **Una pregunta que responde:** "¿Cuántas hectáreas sumó el Salar de Atacama en pozas desde 2020?"
- **Qué cruza:** polígonos de minería mundial (F4), Sentinel-2 (F3) y ubicación de faenas (F1).
- **Por qué es nueva:** los datos mundiales existen, incluida una serie de tiempo de 2026 (F4). Una vista chilena, por faena y conectada a permisos y sanciones, no la encontré.
- **Qué demuestra:** teledetección y ciencia de datos aplicada.
- **Dificultad:** alta. Procesar imágenes requiere más técnica y cómputo.

### Idea 3: ¿Dónde queda la riqueza del cobre?
- **Qué es:** una historia de datos que sigue el cobre desde la mina hasta la comuna.
- **Una pregunta que responde:** "Calama recibe royalty, ¿y cómo cambiaron su pobreza, sus finanzas municipales y su accidentabilidad?"
- **Qué cruza:** exportaciones (F11), royalty por comuna (F6), faenas por comuna (F1), accidentes (F8) y datos sociales de cada comuna (S).
- **Por qué es nueva:** hay informes sobre la distribución del royalty (CESCO, F6), pero no una vista que lo conecte con lo que pasa en el territorio.
- **Qué demuestra:** storytelling con datos, que en un portafolio se ve muy bien.
- **Dificultad:** baja a media. Riesgo: confundir correlación con causa.

### Idea 4: Radar de influencia minera
- **Qué es:** cruzar las audiencias de lobby (F7) de empresas mineras con sus proyectos y decisiones públicas (F1, F10, F12).
- **Una pregunta que responde:** "¿Con qué autoridades se reunió una empresa en los meses antes de una decisión sobre su proyecto?"
- **Por qué es nueva:** el Consejo para la Transparencia ya cruza el lobby con otras bases en salud ([informe](https://www.consejotransparencia.cl/wp-content/uploads/2025/06/Informe-Audiencias-Lobby-Sector-Salud.pdf)), pero no lo encontré aplicado a minería.
- **Riesgo alto:** son personas con nombre. El uso es legal porque los datos son públicos por ley, pero exige mucho cuidado ético.

### Idea 5: Termómetro de insumos mineros
- **Qué es:** anticipar la actividad minera con las importaciones mensuales de insumos clave (explosivos, ácido sulfúrico, neumáticos gigantes, bolas de molienda) (F11), cruzadas con la cartera de inversión (F10).
- **Por qué es nueva:** no encontré un indicador público así.
- **Lo débil:** es más un indicador económico que un producto visual, y le cuesta más demostrar valor a simple vista.

## 4. Comparación preliminar
Puntajes de 1 a 5, **preliminares**: se basan en búsquedas, no en datos descargados. La columna de evidencia dice en qué se apoya cada uno.

| Idea | Novedad | Valor visible en portafolio | Datos accesibles | Factible para 1 persona | Riesgo ético bajo | Evidencia clave |
|---|---|---|---|---|---|---|
| 1. Observatorio de relaves | 4 | 5 | 3 | 4 | 4 | F2 existe (B), pero su URL dio 404; F5 sin descarga masiva confirmada |
| 2. Huella desde el espacio | 3 | 5 | 4 | 2 | 5 | F4 descargable (B); el procesamiento satelital es costoso |
| 3. Riqueza del cobre | 3 | 4 | 3 | 4 | 4 | F6 con datos por comuna en notas (B) |
| 4. Radar de influencia | 4 | 4 | 3 | 3 | 2 | F7 con datos abiertos (B) |
| 5. Termómetro de insumos | 4 | 2 | 4 | 4 | 5 | F11 en Excel (B) |

## 5. Conclusiones
1. **Hay mucha data pública útil fuera de lo ambiental:** satélites, sismos, relaves, royalty, lobby, accidentes y comercio exterior. La novedad está en **cruzarlas**, no en una fuente sola.
2. **El mejor proyecto de portafolio responde una pregunta clara que importa a la gente,** y se puede contar en una imagen. Las ideas 1 y 3 cumplen eso mejor que las demás.
3. **La idea 1 (Observatorio de relaves) es la recomendada:** tiene un tamaño acotado (839 depósitos), importa socialmente, combina técnicas variadas y se ve bien en un mapa. La idea 2 puede ser su segunda fase, aplicando el satélite solo a esos relaves.
4. **Ningún puntaje es definitivo:** el riesgo principal es que el catastro de relaves o los sismos no se puedan descargar en bloque.

## 6. Próximo paso: las cuatro puertas para la idea 1 (un día)
| Puerta | Qué hacer | Se detiene si |
|---|---|---|
| 1. Valor | Buscar 3 señales de que el tema importa (noticias de fallas de relaves, políticas públicas, estudios) | No hay interés público |
| 2. Novedad | Revisar si ya existe un ranking público de exposición de relaves en Chile (Sernageomin, academia, ONG) | Ya existe igual |
| 3. Datos | Descargar el catastro de relaves, el catálogo de sismos y la población por zona, y contar | No se pueden descargar o no traen ubicación |
| 4. Prototipo | Un mapa con los 839 relaves coloreados por un índice simple | No muestra nada que el mapa de Sernageomin no muestre |

## 7. Resultado de las cuatro puertas para la idea 1 (2026-12-05)

| Puerta | Resultado | Evidencia |
|---|---|---|
| 1. Valor | **Pasa.** El tema tiene interés público actual | BioBioChile, agosto 2026: "Hay 839 relaves en Chile: advierten peligro silencioso que crece con lluvias intensas y terremotos" ([nota](https://www.biobiochile.cl/noticias/entrevistas-bbcl/entrevista-nacional/2026/08/01/hay-839-relaves-en-chile-advierten-peligro-silencioso-que-crece-con-lluvias-intensas-y-terremotos.shtml)); CIPER sobre relaves y cambio climático ([columna](https://www.ciperchile.cl/2022/04/13/relaves-mineros-bajo-cambio-climatico-gestion-de-riesgo-de-desastres-gobernanza-e-innovacion/)); El Desconcierto, noviembre 2026 ([nota](https://eldesconcierto.cl/medio-ambiente/aportes-mineros-municipios-desincentivan-el-cierre-relaves-mineros-que-amenazan-contaminar-el-agua-n5464294)) |
| 2. Novedad | **Pasa, con matiz.** No se encontró un ranking público nacional que cruce relaves con exposición. Fundación Chile y Sernageomin describen los factores (volumen, geoquímica, población aguas abajo), pero no publican un índice | Búsqueda del 2026-12-05. Hay análisis periodísticos del catastro (Mongabay) y tesis puntuales |
| 3. Datos | **Pasa.** Ver el detalle abajo | Descargas reales del 2026-12-05 |
| 4. Prototipo | **Pasa.** El cruce muestra cosas que el visor oficial no muestra | Ver hallazgos abajo |

### Datos verificados (descargados y contados)
- **Catastro de relaves 2026 (Sernageomin):** 839 depósitos, todos con coordenadas. Trae empresa, faena, estado 2026, tipo de depósito, método constructivo del muro, volumen y tonelaje autorizados (785 de 839) y la resolución que lo aprueba. Se obtiene del servicio ArcGIS público que usa la página oficial ([catastro](https://www.sernageomin.cl/catastro-relaves.html)).
- **Geoquímica de relaves (Sernageomin):** 2.131 muestras con unos 60 elementos (arsénico, mercurio, plomo, cobre y otros). No comparten identificador con el catastro: se unen por cercanía (751 depósitos tienen una muestra a 1 km o menos).
- **Sismos (USGS, catálogo global abierto):** 2.178 sismos de magnitud 5 o más en Chile desde el año 2000, el mayor de 8,8.
- **Condiciones de uso de Sernageomin:** permiten el uso informativo, educativo, académico y de investigación, citando a Sernageomin, indicando las modificaciones y sin sugerir respaldo oficial ([condiciones](https://www.sernageomin.cl/condiciones-de-uso/)).
- **Población (pendiente):** el Censo 2024 del INE se publicaría por manzana en formato Parquet, según una fuente secundaria. Falta confirmarlo en el sitio del INE.

### Primeros hallazgos del prototipo (preliminares)
- **Estado:** 348 depósitos abandonados, 331 inactivos, 130 activos y 17 en construcción.
- **Concentración:** Coquimbo tiene 423 depósitos, más de la mitad del país; Atacama, 203.
- **Muro "aguas arriba":** 232 depósitos usan este método constructivo, y 125 de ellos están abandonados. (S) Es el método considerado más vulnerable ante sismos; hay que respaldar esta afirmación con una fuente técnica antes de publicarla.
- **Sismos:** 828 de los 839 depósitos tuvieron al menos un sismo de magnitud 5 o más a 50 km o menos desde el año 2000; 372 tuvieron uno de magnitud 7 o más a 150 km o menos.
- **Arsénico:** mediana de 10 ppm y percentil 90 de 759 ppm en los depósitos con muestra cercana. El máximo (603.458 ppm, Taltal) es tan alto que puede ser un error de unidad: hay que revisarlo antes de mostrarlo.

### Límites conocidos
- La unión entre geoquímica y depósitos es por cercanía, no por identificador.
- "Aguas abajo" requiere un modelo de terreno. La primera versión usaría población en un radio, y la segunda, la dirección real del flujo.
- El índice mide **exposición**, no probabilidad de falla. Debe decirlo en todas partes.

### Conclusión
La idea 1 pasa las cuatro puertas. Se puede empezar, con un alcance mínimo: un mapa nacional con los 839 depósitos, cuatro capas (estado y muro, sismos, geoquímica y población) y un índice de exposición explicado paso a paso.
