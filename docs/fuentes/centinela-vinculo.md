# Centinela: vínculo RCA ↔ SEIA ↔ sancionatorio (T-010)

Generado con `python -m ingestion.snifa.link_unit` a partir de los fixtures de `tests/fixtures/snifa/` (captura 2026-12-04, fuente: SNIFA, unidad fiscalizable 11667).

**Resultado clave:** el sancionatorio `D-254-2022` (multa 809 UTA, pagada, término 2026-01-13) se vincula a la **RCA 31/1997 "El Tesoro"**, que SNIFA ya lista bajo la unidad Minera Centinela. La cadena **faena → RCA → expediente SEIA → sancionatorio** es trazable con datos públicos de una sola fuente.

**Calidad observada:** una RCA sin número (`/1995`, Mina Leonor) y titulares vacíos en algunas filas. El número de RCA trae ceros variables: se normaliza.

| RCA | Año | Proyecto | Titular | Expediente SEIA | Sancionatorio |
|---|---|---|---|---|---|
| /1995 | 1995 | MINA LEONOR | Compañia Contractual Minera Leonor | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=3024 |  |
| 31/1997 | 1997 | EL TESORO | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=322 | D-254-2022 |
| 10/1998 | 1998 | LINEA DE TRANSMISION ELECTRICA ENCUENTRO EL TESORO |  | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=173 |  |
| 203/2003 | 2003 | MODIFICACION DEPOSITO DE RIPIOS | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=116570 |  |
| 134/2004 | 2004 | USO DE ACEITES LUBRICANTES RESIDUALES EN LA FRAGMENTACION DE ROCAS EN MINERA EL TESORO | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=348431 |  |
| 203/2005 | 2005 | OPTIMIZACION DE LA CAPACIDAD DE TRATAMIENTO DE MINERAL | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=640197 |  |
| 251/2006 | 2006 | PLANTA DE TRATAMIENTO DE RESIDUOS SOLIDOS | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=1551218 |  |
| 356/2007 | 2007 | CONTINUIDAD OPERACIONAL DE MINERA EL TESORO: EXPLOTACION DE YACIMIENTOS DE OXIDOS DEL DISTRITO SIERRA GORDA | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=2242618 |  |
| 212/2008 | 2008 | PROYECTO ESPERANZA | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=2353283 |  |
| 394/2008 | 2008 | LINEA 1 X 220 KV S/E TESORO S/E ESPERANZA | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=3117172 |  |
| 148/2008 | 2008 | CONSTRUCCION Y OPERACION PARQUE DE GENERACION ELECTRICA E INSTALACIONES COMPLEMENTARIAS DE MINERA EL TESORO | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=2619330 |  |
| 242/2008 | 2008 | AMPLIACION DE CAPACIDAD DE ALMACENAMIENTO DE COMBUSTIBLE EN MINERA EL TESORO | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=2829765 |  |
| 161/2009 | 2009 | LINEA 2X 220 KV S/E EL COBRE S/E ESPERANZA | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=3450911 |  |
| 49/2009 | 2009 | LIXIVIACION DEL ACOPIO DE MINERAL OXIDADO | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=3222990 |  |
| 240/2009 | 2009 | AUMENTO DE LA CAPACIDAD DE ALMACENAMIENTO DE ACIDO SULFURICO | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=3732757 |  |
| 199/2009 | 2009 | ACTUALIZACION PROYECTO ESPERANZA | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=3409485 |  |
| 241/2010 | 2010 | SEGUNDA ACTUALIZACION PROYECTO ESPERANZA | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=4510219 |  |
| 225/2010 | 2010 | CONTINUIDAD OPERACIONAL MINERA EL TESORO: EXPLOTACION YACIMIENTO MIRADOR Y AMPLIACION SUPERFICIE DEPOSITO DE RIPIOS | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=4440965 |  |
| 2/2011 | 2011 | UNIDAD DE FILTRADO DE ACEITES USADOS | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=4967199 |  |
| 194/2011 | 2011 | PLANTA TERMO SOLAR PARA CALENTAMIENTO DE SOLUCIONES | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=5795926 |  |
| 113/2012 | 2012 | TERCERA ACTUALIZACION PROYECTO ESPERANZA | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=6245619 |  |
| 111/2012 | 2012 | MIRADOR Y CENTRO DE DIFUSION AMBIENTAL OJOS DE OPACHE MINERA EL TESORO CALAMA REGION DE ANTOFAGASTA | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=6297784 |  |
| 358/2013 | 2013 | CUARTA ACTUALIZACION DEL PROYECTO ESPERANZA - OPTIMIZACION DEL PROCESO | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=8257199 |  |
| 431/2014 | 2014 | CONTINUIDAD OPERACIONAL: AUMENTO DE CAPACIDAD DE PROCESAMIENTO Y MODIFICACION PLANTA SX | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=2129171225 |  |
| 215/2015 | 2015 | INTEGRACION MINERA CENTINELA | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=2130056928 |  |
| 436/2016 | 2016 | DESARROLLO MINERA CENTINELA | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=2130502645 |  |
| 325/2017 | 2017 | OPTIMIZACION DEPOSITO DE RELAVES ESPESADOS Y OBRAS ANEXAS | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=2132047108 |  |
| 173/2018 | 2018 | CALENTADOR DE SOLUCIONES PLANTA SX-EW | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=2138955329 |  |
| 58/2019 | 2019 | ACTUALIZACION PROYECTO DESARROLLO MINERA CENTINELA | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=2140811184 |  |
| 16/2019/2019 | 2019 | CONTINUIDAD OPERACIONAL PROYECTO INTEGRACION | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=2139187474 |  |
| 56/2019 | 2019 | SUBESTACION CENTINELA | RED ELECTRICA DEL NORTE 2 S.A. | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=2141220439 |  |
| 20210200198/2021 | 2021 | SECCIONAMIENTO LINEA 2X220 KV EL COBRE ? ESPERANZA Y ADECUACIONES EN S/E CENTINELA | RED ELECTRICA DEL NORTE 2 S.A. | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=2150864181 |  |
| 20210200196/2021 | 2021 | PROYECTO ALTERNATIVO DEPOSITACION DE RELAVES EN RAJO | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=2150683397 |  |
| 267/2021 | 2021 | PROYECTO POLO SUR Y OPTIMIZACION MINERA CENTINELA | MINERA CENTINELA | http://seia.sea.gob.cl/expediente/ficha/fichaPrincipal.php?id_expediente=2147474041 |  |
