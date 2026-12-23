# Índice del cuaderno Consolidado-Abierto-Proyectos-Integracion

**Licencia de este índice:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Este documento es la fuente de solo lectura para el cuaderno único de NotebookLM «Consolidado-Abierto-Proyectos-Integracion». Sirve de atlas: enlaza los repositorios canónicos de GitHub por bloques temáticos y la cronología de los cuadernos de NotebookLM. No sustituye a cada repositorio y no debe cargarse como un único saco que mezcle fusión, medicina y gravedad (la guía de 30 de agosto de 2026 ya advierte que mezclar clústeres contamina las respuestas).

Se ha fusionado aquí, sin crear un segundo índice, la cronología de 128 cuadernos y las 7 agrupaciones del paquete `gemini_integracion_20261122`, reconciliadas con los 20 bloques de este atlas. **No incluye** PDF de Google Drive, documentos personales ni datos personales. **No cambia** permisos, no crea routines ni publica el cuaderno: eso queda para cuando Lázaro lo autorice y lo configure él.

Los 59 repositorios de [canelonemf-byte](https://github.com/canelonemf-byte) estaban ya en público el 27-11-2026. El 17-12-2026 la cuenta tiene **62 repositorios públicos**: los 59 anteriores (con `ags-core-v3-5` renombrado a `ags-core_v3_6_1_final`), más `Android-USB-Backup-Optimizer-v3.1` (creado el 11-12-2026) y los dos repositorios creados el 16-12-2026 que se añaden en el anexo. «Abrir» aquí significa organizar, citar y advertir, no cambiar el interruptor de visibilidad.

## Cuaderno anfitrión

El proyecto único se mejora sobre una fuente que ya existe, no se parte de un cuaderno vacío:

- **Título:** Organizar todo los proyectos y dejarlo en abierto para todos los públicos
- **Identificador:** `notebooks/6e8af60a-ad54-4267-ac36-f0fc98c64bf6`
- **Creado:** 22 de noviembre de 2026, 13:49 (Europe/Madrid, CET)
- **Bloque:** B20 — Atlas e integración
- **Repositorio de apoyo en GitHub:** [proyectos-cientificos](https://github.com/canelonemf-byte/proyectos-cientificos)

En la cronología es el n.º 127. El destino de este índice sigue llamándose «Consolidado-Abierto-Proyectos-Integracion» y se aporta como mejora sobre ese cuaderno anfitrión (`mejora_sobre_fuente_existente`). No se ha tocado NotebookLM en esta sesión.

## Cómo leer los estados

- **Grupo A:** listo para presentarse como trabajo abierto, con su LICENSE real.
- **Grupo B:** se puede presentar tras las correcciones ya subidas a GitHub el 27 de noviembre de 2026 (rama por defecto).
- **Grupo C:** se mantiene la restricción tal como está. La LICENSE de esos ocho repositorios no se ha tocado. Hay que leer el aviso de cada uno (derechos reservados, no comercial o patente).
- **Pendiente de contraste interno** y **E0–E6 PENDIENTE DE VERIFICACIÓN:** se conservan para el contenido interno de los cuadernos y para los niveles de evidencia científica, que no se han reevaluado en esta sesión. El contraste que sí se ha hecho (MANIFEST y cruce con GitHub) aparece más abajo, con el estado real de cada elemento.

Autor: Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de inteligencia artificial. Esta versión: 27 de noviembre de 2026 (Europe/Madrid, CET); actualización del 17 de diciembre de 2026 (Europe/Madrid, CET).

## Taxonomía única: 20 bloques y equivalencia con las 7 agrupaciones

La taxonomía canónica de este índice son los **20 bloques (B01–B20)**. Las 7 agrupaciones A–G del paquete de 22 de noviembre de 2026 no se usan en paralelo: se leen como una vista previa, más gruesa, de los mismos proyectos.

| Agrupación del paquete (7) | Dominio | Bloques canónicos (20) | Cómo se reconcilia |
|---|---|---|---|
| A | Núcleo AGS / Agentes / LoRa / Marco General | B17, B20, B16 | ags-core, ags-core_v3_6_1_final (antes ags-core-v3-5) y agsgpt-lora van a B17; omniscience-lora también se cita en B16; proyectos-cientificos es B20. |
| B | Computación cuántica, hardware, topología y seguridad postcuántica | B12, B13, B15, B19, B10, B17 | Topología y fractal → B12; arquitectura y ordenadores → B13; cifrado e inmunidad → B15; Quantum Blueprint → B19; sensores-cuanticos → B10; q-matrix → B17 (anexo del plan). |
| C | Inteligencia artificial, redes neuronales y memoria cognitiva | B17 | nnc, red-neuronal-gpt-pytorch y los de memoria o neuromórficos caen en B17. hybrix no tiene repositorio público en GitHub (comprobado el 27-11-2026). |
| D | Biotecnología, medicina, neurociencia y biología cuántica | B08, B07, B14, B05, B11 | Péptidos, neuro y diagnóstico → B08; microbiota → B07; FMO → B14; QSM → B05. pliegue aparece en D en el paquete de 7, pero en los 20 bloques está en B11. |
| E | Energía, fusión, propulsión y transición energética | B01, B03, B04, B20 | Helio-3 y QMC-H3 → B01 (helioatlas queda en el grupo C, no se promociona); MEI-RIT → B03; CERO-A → B04; España sin petróleo y fusi-n-carpeta- → energía / B20. |
| F | Materiales, nanociencia, fotónica, física fundamental y química | B02, B06, B10, B11, B13, B15 | IQM-He3 → B02; MetaNO → B06; GlyD, LD-Chip y AtomVisor → B10; control-tiempo-gravedad → B11; fotónica y SWCNT → B13; Pantographix → B15. gravedad y oraculo-mesoscopico no tienen repo público. |
| G | Omniscience y Matriz El Prat | B16, B18 | omniscience y omniscience-nano → B16; matriz-el-prat y su duplicado no canónico → B18. omniscience-campanas es una ficha, no un repositorio. |

Tres repositorios están hoy en GitHub y no figuraban en las 7 agrupaciones ni en `01_indice.json` del 22-11-2026: [agsgpt](https://github.com/canelonemf-byte/agsgpt) (B17), [aurora-revert](https://github.com/canelonemf-byte/aurora-revert) (B09) y [ciclohoja-el-prat](https://github.com/canelonemf-byte/ciclohoja-el-prat) (B18).

## B01 — Helio-3 y QMC-H3

- [helio3-fusion-qmc-h3](https://github.com/canelonemf-byte/helio3-fusion-qmc-h3) — licencia: MIT; estado: grupo B; papel: canónico del bloque
- [Recolecci-n_de_Helio-3](https://github.com/canelonemf-byte/Recolecci-n_de_Helio-3) — licencia: todos los derechos reservados; patente en trámite; estado: grupo C; papel: no promocionar como canónico
  - Aviso (grupo C): todos los derechos reservados y patente en trámite. No es una licencia abierta ni una autorización de uso comercial. Esta restricción se mantiene.
  - No se usa como canónico del bloque Helio-3; el canónico abierto es helio3-fusion-qmc-h3.

*Nota de organización:* helioatlas-helio3 queda en el grupo C por patente y derechos reservados

## B02 — IQM-He3

- [iqm-he3-anti-platform](https://github.com/canelonemf-byte/iqm-he3-anti-platform) — licencia: MIT; estado: grupo A; papel: canónico del bloque

## B03 — Propulsión MEI-RIT

- [mei-rit-propulsion](https://github.com/canelonemf-byte/mei-rit-propulsion) — licencia: MIT (archivo LICENSE); los documentos mencionan patente en trámite; estado: grupo C; papel: canónico del bloque
  - Aviso (grupo C): el archivo LICENSE es MIT, pero los documentos mencionan patente en trámite. No se debe asumir un uso libre de la tecnología descrita. Esta restricción se mantiene.

*Nota de organización:* Canónico técnico, pero grupo C hasta que Lázaro decida sobre la patente citada en los documentos

## B04 — CERO-A

- [cero-a-amoniaco](https://github.com/canelonemf-byte/cero-a-amoniaco) — licencia: MIT (archivo LICENSE); varios documentos del propio repo declaran CC0 1.0; estado: grupo C; papel: canónico del bloque
  - Aviso (grupo C): el archivo LICENSE es MIT, pero varios documentos declaran CC0 1.0. Hasta que Lázaro unifique el criterio, no se da por resuelta la licencia de esos textos. Esta situación se mantiene.

*Nota de organización:* Grupo C hasta unificar MIT y CC0

## B05 — QSM

- [quantumsynovia-metalub](https://github.com/canelonemf-byte/quantumsynovia-metalub) — licencia: todos los derechos reservados; carácter confidencial; estado: grupo C; papel: canónico del bloque
  - Aviso (grupo C): todos los derechos reservados y carácter confidencial. No es una licencia abierta ni una autorización de uso comercial. Esta restricción se mantiene.

*Nota de organización:* Grupo C: hoy público con LICENSE confidencial

## B06 — MetaNO

- [metano-oxido-nitrico](https://github.com/canelonemf-byte/metano-oxido-nitrico) — licencia: MIT; estado: grupo A; papel: canónico del bloque

## B07 — Microbiota y nano

- [metanano-microbiota-quantum](https://github.com/canelonemf-byte/metanano-microbiota-quantum) — licencia: MIT (archivo LICENSE); los documentos incluyen un borrador de patente; estado: grupo C; papel: canónico del bloque
  - Aviso (grupo C): el archivo LICENSE es MIT, pero hay un borrador de patente en los documentos. No se debe asumir un uso libre de la tecnología descrita. Esta restricción se mantiene.

*Nota de organización:* Grupo C por borrador de patente

## B08 — Péptidos y neuro

- [peptidos-terapeuticos-ia](https://github.com/canelonemf-byte/peptidos-terapeuticos-ia) — licencia: MIT (archivo LICENSE); los documentos presentan protocolos como patente; estado: grupo C; papel: canónico del bloque
  - Aviso (grupo C): el archivo LICENSE es MIT, pero los documentos presentan protocolos como patente. No se debe asumir un uso libre de la tecnología descrita. Esta restricción se mantiene.
- [neuro-kinetic-parkinson-alzheimer](https://github.com/canelonemf-byte/neuro-kinetic-parkinson-alzheimer) — licencia: MIT; estado: grupo A; papel: satélite
- [Plataforma-de-Neuromodulaci-n-de-Precisi-n-NeuroGlyQ](https://github.com/canelonemf-byte/Plataforma-de-Neuromodulaci-n-de-Precisi-n-NeuroGlyQ) — licencia: MIT; estado: grupo A; papel: satélite

*Nota de organización:* El canónico de péptidos está en el grupo C por textos de patente; los satélites neuro están en A

## B09 — AURORA-REVERT

- [aurora-revert](https://github.com/canelonemf-byte/aurora-revert) — licencia: MIT (LICENSE); el proyecto también declara CC BY 4.0 para documentación cuando aplica; estado: grupo A; papel: canónico del bloque

## B10 — Sensores y LD-Chip

- [sensores-cuanticos](https://github.com/canelonemf-byte/sensores-cuanticos) — licencia: MIT; estado: grupo A; papel: canónico del bloque
- [Implementaci-n-del-Sensor-GlyD-QSense](https://github.com/canelonemf-byte/Implementaci-n-del-Sensor-GlyD-QSense) — licencia: CC BY-NC-ND 4.0; estado: grupo C; papel: satélite
  - Aviso (grupo C): derechos de uso restringidos. Licencia CC BY-NC-ND 4.0: no comercial y sin obras derivadas. Esta restricción se mantiene.
- [Chip-cuantico-fotonico-hibrido-Lazarus_DeepSeek-LD-Chip](https://github.com/canelonemf-byte/Chip-cuantico-fotonico-hibrido-Lazarus_DeepSeek-LD-Chip) — licencia: MIT; estado: grupo A; papel: satélite

*Nota de organización:* glyd-qsense es satélite de contenido, pero grupo C por CC BY-NC-ND

## B11 — Tiempo, gravedad y pliegue

- [Convergencia-Tecnol-gica-El-Control-del-Tiempo-y-la-Gravedad](https://github.com/canelonemf-byte/Convergencia-Tecnol-gica-El-Control-del-Tiempo-y-la-Gravedad) — licencia: MIT (NOTICE de atribución bibliográfica, no es una segunda licencia); estado: grupo A; papel: canónico del bloque
- [pliegue](https://github.com/canelonemf-byte/pliegue) — licencia: MIT; estado: grupo A; papel: satélite

## B12 — Topología, CymaQuantum y fractal

- [quantum-topology-2026](https://github.com/canelonemf-byte/quantum-topology-2026) — licencia: MIT; estado: grupo A; papel: canónico del bloque
- [cymaquantum-resonator](https://github.com/canelonemf-byte/cymaquantum-resonator) — licencia: MIT; estado: grupo A; papel: satélite
- [fractal-quantum-engineering](https://github.com/canelonemf-byte/fractal-quantum-engineering) — licencia: MIT; estado: grupo A; papel: satélite
- [fractal-quantum-hardware](https://github.com/canelonemf-byte/fractal-quantum-hardware) — licencia: MIT; estado: grupo A; papel: satélite
- [ecosistema-cuantico-fractal](https://github.com/canelonemf-byte/ecosistema-cuantico-fractal) — licencia: MIT; estado: grupo A; papel: satélite

## B13 — Fotónica y arquitectura cuántica

- [futuro-fotonica](https://github.com/canelonemf-byte/futuro-fotonica) — licencia: MIT; estado: grupo A; papel: canónico del bloque
- [swcnt-sintesis-quiral](https://github.com/canelonemf-byte/swcnt-sintesis-quiral) — licencia: MIT; estado: grupo B; papel: satélite
- [Proyecto-Helios-Aether-Una_hoja_de_ruta_para_la_computacion_cuntica_topologica](https://github.com/canelonemf-byte/Proyecto-Helios-Aether-Una_hoja_de_ruta_para_la_computacion_cuntica_topologica) — licencia: MIT; estado: grupo A; papel: satélite
- [next-gen-quantum-architecture](https://github.com/canelonemf-byte/next-gen-quantum-architecture) — licencia: MIT; estado: grupo A; papel: satélite
- [Chip-cuantico-fotonico-hibrido-Lazarus_DeepSeek-LD-Chip](https://github.com/canelonemf-byte/Chip-cuantico-fotonico-hibrido-Lazarus_DeepSeek-LD-Chip) — licencia: MIT; estado: grupo A; papel: satélite

*Nota de organización:* swcnt queda en B hasta retirar el correo personal

## B14 — Hibridación FMO-IA

- [hibridacion-ia-biologica-fmo](https://github.com/canelonemf-byte/hibridacion-ia-biologica-fmo) — licencia: MIT; estado: grupo A; papel: canónico del bloque

## B15 — Cifrado e inmunidad

- [total-quantum-immunity](https://github.com/canelonemf-byte/total-quantum-immunity) — licencia: MIT; estado: grupo A; papel: canónico del bloque
- [api-seguridad-postcuantica](https://github.com/canelonemf-byte/api-seguridad-postcuantica) — licencia: Apache-2.0; estado: grupo A; papel: satélite
- [pantographix-shield](https://github.com/canelonemf-byte/pantographix-shield) — licencia: MIT; estado: grupo A; papel: satélite

## B16 — OMNISCIENCE

- [omniscience](https://github.com/canelonemf-byte/omniscience) — licencia: MIT; estado: grupo B; papel: canónico del bloque
- [omniscience-lora](https://github.com/canelonemf-byte/omniscience-lora) — licencia: MIT; estado: grupo A; papel: satélite
- [omniscience-nano](https://github.com/canelonemf-byte/omniscience-nano) — licencia: MIT; estado: grupo A; papel: satélite

*Nota de organización:* El canónico queda en B hasta revisar el correo; los satélites están en A

## B17 — Plataforma IA

- [agsgpt](https://github.com/canelonemf-byte/agsgpt) — licencia: MIT; estado: grupo A; papel: canónico del bloque
- [ags-core](https://github.com/canelonemf-byte/ags-core) — licencia: MIT; estado: grupo A; papel: satélite
- [agsgpt-lora](https://github.com/canelonemf-byte/agsgpt-lora) — licencia: MIT; estado: grupo A; papel: satélite
- [nnc](https://github.com/canelonemf-byte/nnc) — licencia: MIT; estado: grupo B; papel: satélite
  - En local se han sustituido literales de prueba por marcadores. Hay dos PDF repetidos en `docs/` y `nnc_system/docs/`; no se ha podido confirmar la autoría, así que no se ha borrado ninguno (queda pendiente).
- [Construccion-de-una-Red-AGs_Core_v3](https://github.com/canelonemf-byte/Construccion-de-una-Red-AGs_Core_v3) — licencia: MIT; estado: grupo A; papel: satélite
- [ags-core_v3_6_1_final](https://github.com/canelonemf-byte/ags-core_v3_6_1_final) — licencia: MIT; estado: grupo B; papel: no promocionar como canónico
  - Nombre anterior: `ags-core-v3-5`. La URL antigua redirige al nombre actual (comprobado el 17-12-2026).
  - No es el escaparate de la plataforma IA (ese papel lo tiene agsgpt). En local se ha enmascarado una posible clave y se han retirado de `knowledge/` las copias de textos del grupo C. El historial de git sigue conservando el valor anterior: si la clave era real, hay que rotarla.

*Nota de organización:* agsgpt es el de actividad más reciente (25-11-2026). ags-core_v3_6_1_final (antes ags-core-v3-5) no debe ser el escaparate hasta limpiar knowledge/ y el hallazgo de Hybrix. No borrar; no promocionar.

## B18 — Municipal El Prat

- [matriz-el-prat](https://github.com/canelonemf-byte/matriz-el-prat) — licencia: MIT (código) y CC BY 4.0 (documentos); estado: grupo A; papel: canónico del bloque
- [ciclohoja-el-prat](https://github.com/canelonemf-byte/ciclohoja-el-prat) — licencia: MIT (código) y CC BY 4.0 (documentos); estado: grupo B; papel: satélite
  - El repositorio en GitHub estaba vacío. En local se ha preparado contenido propio (modelo, scripts e informe), sin PDF de terceros ni volcados con correos. Pendiente de que Lázaro escriba «sube».
- [proyecto-matriz-el-prat](https://github.com/canelonemf-byte/proyecto-matriz-el-prat) — licencia: MIT; estado: grupo B; papel: no promocionar como canónico
  - No se archiva ni se renombra. El README local de la rama `apertura-20261127` redirige al canónico [matriz-el-prat](https://github.com/canelonemf-byte/matriz-el-prat).

*Nota de organización:* proyecto-matriz-el-prat es el duplicado más antiguo; ciclohoja-el-prat está vacío y no debe anunciarse hasta tener contenido

## B19 — The Quantum Blueprint

- [The-Quantum-Blueprint-Visual-Production-Guide](https://github.com/canelonemf-byte/The-Quantum-Blueprint-Visual-Production-Guide) — licencia: MIT; estado: grupo A; papel: canónico del bloque

*Nota de organización:* Comunicación audiovisual, no ingeniería del reactor

## B20 — Atlas e integración

- [proyectos-cientificos](https://github.com/canelonemf-byte/proyectos-cientificos) — licencia: CC BY 4.0; estado: grupo A; papel: canónico del bloque
- [fusi-n-carpeta-](https://github.com/canelonemf-byte/fusi-n-carpeta-) — licencia: MIT (código) y CC BY 4.0 (documentación y dataset); estado: grupo A; papel: satélite

*Nota de organización:* proyectos-cientificos, con LICENSE CC BY 4.0, puede servir de índice textual en GitHub mientras se crea el cuaderno único

## Anexo — repositorios no asignados a un bloque en el plan de 27-11-2026

Estos repositorios existen y deben aparecer en el índice. Se listan junto al bloque más cercano, sin desplazar a los canónicos del plan.

### Cercanos a B08 Péptidos y neuro / salud

- [omni-diagnostico-medico](https://github.com/canelonemf-byte/omni-diagnostico-medico) — licencia: CC BY-NC-SA 4.0; estado: grupo C
  - Aviso (grupo C): derechos de uso restringidos. Licencia CC BY-NC-SA 4.0: no comercial, con share-alike. Esta restricción se mantiene.

### Cercanos a B10 Sensores y LD-Chip

- [atomvisor-microscopio-atomos](https://github.com/canelonemf-byte/atomvisor-microscopio-atomos) — licencia: MIT; estado: grupo A

### Cercanos a B13 Fotónica y arquitectura cuántica

- [Atlas0-ordenador2.6-x-10-](https://github.com/canelonemf-byte/Atlas0-ordenador2.6-x-10-) — licencia: MIT; estado: grupo A
- [ordenador-hibrido-no-binario](https://github.com/canelonemf-byte/ordenador-hibrido-no-binario) — licencia: MIT; estado: grupo A
- [lecn-llp-evolucion-cuantica](https://github.com/canelonemf-byte/lecn-llp-evolucion-cuantica) — licencia: MIT; estado: grupo A

### Cercanos a B14 Hibridación y formalismos

- [logarithmus-biologicus-quanticus](https://github.com/canelonemf-byte/logarithmus-biologicus-quanticus) — licencia: MIT; estado: grupo A
- [nanocreativon-formalismo](https://github.com/canelonemf-byte/nanocreativon-formalismo) — licencia: MIT; estado: grupo A

### Cercanos a B17 Plataforma IA

- [memoria-cognitiva-ia](https://github.com/canelonemf-byte/memoria-cognitiva-ia) — licencia: MIT; estado: grupo A
- [NanoTubos-000_Computaci-n-con-nanotubos-avanzados](https://github.com/canelonemf-byte/NanoTubos-000_Computaci-n-con-nanotubos-avanzados) — licencia: MIT; estado: grupo A
- [nuevos-inventos-ia](https://github.com/canelonemf-byte/nuevos-inventos-ia) — licencia: MIT; estado: grupo A
- [Plataforma_Q-MATRIX](https://github.com/canelonemf-byte/Plataforma_Q-MATRIX) — licencia: MIT; estado: grupo A

### Cercanos a B20 Atlas e integración / otros

- [espana-sin-petroleo](https://github.com/canelonemf-byte/espana-sin-petroleo) — licencia: MIT; estado: grupo A
- [apoquadina-3](https://github.com/canelonemf-byte/apoquadina-3) — licencia: MIT; estado: grupo A
- [Depuradora-microplasticos_REMPLAST-Q_-Micro-pl-sticos](https://github.com/canelonemf-byte/Depuradora-microplasticos_REMPLAST-Q_-Micro-pl-sticos) — licencia: MIT; estado: grupo A

### Creados después del 27-11-2026 (añadidos el 17-12-2026)

Comprobados en GitHub el 17-12-2026. No estaban en el plan de 27-11-2026, así que no se les asigna bloque ni grupo A/B/C: ambos quedan **pendientes** de asignación.

- [proyecto-cuantico-multiescala](https://github.com/canelonemf-byte/proyecto-cuantico-multiescala) — licencia: CC BY 4.0 (archivo LICENSE; GitHub no la detecta: NOASSERTION); estado: pendiente; descripción en GitHub: "" (sin descripción); creado: 16-12-2026 13:58 (Europe/Madrid, CET); rama por defecto: `main`; visibilidad: público; lenguaje: Python
- [complete-quantum-multiscale-repo-with-OAM-6G-7G-maestro_multiescala](https://github.com/canelonemf-byte/complete-quantum-multiscale-repo-with-OAM-6G-7G-maestro_multiescala) — licencia: MIT (archivo LICENSE; GitHub no la detecta: NOASSERTION); estado: pendiente; descripción en GitHub: "" (sin descripción); creado: 16-12-2026 16:44 (Europe/Madrid, CET); rama por defecto: `main`; visibilidad: público; lenguaje: Python

No incluido en esta actualización: [Android-USB-Backup-Optimizer-v3.1](https://github.com/canelonemf-byte/Android-USB-Backup-Optimizer-v3.1), público y creado el 11-12-2026 17:10 (Europe/Madrid, CET); su incorporación al índice queda pendiente de decisión de Lázaro.

## Contraste del paquete gemini_integracion_20261122

Fuentes contrastadas en solo lectura el 27 de noviembre de 2026 (Europe/Madrid, CET), desde `/workspace/zips_t148/db3a269e42d8/gemini_integracion_20261122`. No se ha copiado el paquete a GitHub (evitar duplicar fichas que ya viven en cada repo).

### MANIFEST.sha256

Se ejecutó `sha256sum -c MANIFEST.sha256` en la raíz del paquete: **90 de 90 huellas coinciden** (salida OK, código de salida 0). En el disco hay 91 archivos: los 90 del manifiesto más el propio `MANIFEST.sha256`, que no se autoincluye. El JSON de integración de Lázaro cita 93 entradas del ZIP: la diferencia encaja con entradas de directorio del archivo comprimido, no con un fallo de huella. Nada se ha inventado ni se ha «arreglado» a mano.

### Cruce de `01_indice.json` con GitHub (27-11-2026)

El índice del 22-11-2026 declara 59 fichas (56 repos públicos ese día, 2 solo locales y 1 publicación pendiente). Hoy hay **59 repositorios públicos** en la cuenta, pero no son exactamente las mismas 59 fichas.

| Ficha del paquete | ¿En GitHub hoy? | Nivel E declarado el 22-11 | Estado real el 27-11-2026 |
|---|---|---|---|
| `agsgpt-lora` | sí | E1 | Existe en GitHub (público) el 27-11-2026. |
| `api-seguridad-postcuantica` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `apoquadina-3` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `atlas0-ordenador2-6-x-10` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `atomvisor-microscopio-atomos` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `Proyecto-Helios-Aether-Una_hoja_de_ruta_para_la_computacion_cuntica_topologica` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `cero-a-amoniaco` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `control-tiempo-gravedad` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `cymaquantum-resonator` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `ecosistema-cuantico-fractal` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `espana-sin-petroleo` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `fractal-quantum-engineering` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `fractal-quantum-hardware` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `fusi-n-carpeta` | sí | E1 | Existe en GitHub (público) el 27-11-2026. |
| `futuro-fotonica` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `glyd-qsense` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `gravedad` | no | E1 | Sigue sin repositorio público en GitHub (igual que el 22-11-2026). Solo local, según el paquete. |
| `helio3-fusion-qmc-h3` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `helioatlas-helio3` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `hibridacion-ia-biologica-fmo` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `hybrix` | no | pendiente | Sigue sin repositorio público: el 27-11-2026 GitHub no resuelve canelonemf-byte/hybrix. El paquete ya lo dejaba como publicación pendiente. |
| `iqm-he3-anti-platform` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `ld-chip` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `lecn-llp-evolucion-cuantica` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `logarithmus-biologicus-quanticus` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `matriz-el-prat` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `mei-rit-propulsion` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `memoria-cognitiva-ia` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `metanano-microbiota-quantum` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `metano-oxido-nitrico` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `nanocreativon-formalismo` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `neuro-kinetic-parkinson-alzheimer` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `neuroglyq` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `next-gen-quantum-architecture` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `nnc` | sí | E3_software;E1_deteccion | Existe en GitHub (público) el 27-11-2026. |
| `nt-000-neuromorphic` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `nuevos-inventos-ia` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `omni-diagnostico-medico` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `omniscience` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `oraculo-mesoscopico` | no | pendiente | Sigue sin repositorio público en GitHub (igual que el 22-11-2026). Solo local, según el paquete. |
| `ordenador-hibrido-no-binario` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `pantographix-shield` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `peptidos-terapeuticos-ia` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `pliegue` | sí | E1 | Existe en GitHub (público) el 27-11-2026. |
| `q-matrix-autonomous-control` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `quantum-blueprint` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `quantum-topology-2026` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `quantumsynovia-metalub` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `red-neuronal-gpt-pytorch` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `remplast-q` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `sensores-cuanticos` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `swcnt-sintesis-quiral` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `total-quantum-immunity` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `ags-core-v3-5` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. Hoy se llama `ags-core_v3_6_1_final`. |
| `ags-core` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `omniscience-nano` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `omniscience-lora` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `proyectos-cientificos` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |
| `proyecto-matriz-el-prat` | sí | pendiente | Existe en GitHub (público) el 27-11-2026. |

Repositorios públicos de hoy que **no** estaban en `01_indice.json`:
- [agsgpt](https://github.com/canelonemf-byte/agsgpt)
- [aurora-revert](https://github.com/canelonemf-byte/aurora-revert)
- [ciclohoja-el-prat](https://github.com/canelonemf-byte/ciclohoja-el-prat)

**E0–E6 PENDIENTE DE VERIFICACIÓN.** El índice del 22-11-2026 declara 54 fichas con nivel «pendiente», 4 con E1 y 1 mixta (`E3_software;E1_deteccion`, NNC). En esta sesión no se ha reevaluado la evidencia científica de ningún proyecto. Los niveles de arriba son los que ya constaban en el paquete, no una certificación nueva.

### Cruce de `04_combinaciones.json` (22 combinaciones)

Estados que declaraba el paquete el 22-11-2026: 11 verificadas, 2 `verificada_config`, 8 pendientes y 1 propuesta. **No se han vuelto a ejecutar los servicios locales ni las llamadas a APIs el 27-11-2026**, así que no se da por viva una verificación de hace cinco días.

| Id | Combinación | Estado en el paquete (22-11) | Estado real el 27-11-2026 |
|---|---|---|---|
| C01 | Apps web personales → contador de visitas de AGs-Core | verificada | Declarado «verificada» el 22-11-2026. No se ha vuelto a comprobar en vivo el 27-11-2026. Verificada el 22-11-2026; revalidación en esta sesión: pendiente. |
| C02 | AGs-Core → LiteLLM → Grok (xAI) | verificada_config | Declarado «verificada_config» el 22-11-2026. No se ha vuelto a comprobar en vivo el 27-11-2026. Verificada_config el 22-11-2026; revalidación en esta sesión: pendiente. |
| C03 | AGs-Core gemini_reviewer → LiteLLM → Gemini API | verificada_config | Declarado «verificada_config» el 22-11-2026. No se ha vuelto a comprobar en vivo el 27-11-2026. Verificada_config el 22-11-2026; revalidación en esta sesión: pendiente. |
| C04 | LiteLLM → Ollama → DeepSeek-R1 destilado local | verificada | Declarado «verificada» el 22-11-2026. No se ha vuelto a comprobar en vivo el 27-11-2026. Verificada el 22-11-2026; revalidación en esta sesión: pendiente. |
| C05 | HYBRIX L5 → Gemini (meta-agente) | verificada | Declarado «verificada» el 22-11-2026. No se ha vuelto a comprobar en vivo el 27-11-2026. Verificada el 22-11-2026; revalidación en esta sesión: pendiente. |
| C06 | Autopilot → cola SQLite del supervisor → informes por proyecto | verificada | Declarado «verificada» el 22-11-2026. No se ha vuelto a comprobar en vivo el 27-11-2026. Verificada el 22-11-2026; revalidación en esta sesión: pendiente. |
| C07 | build_app_reports → DB y Excel propios por app | verificada | Declarado «verificada» el 22-11-2026. No se ha vuelto a comprobar en vivo el 27-11-2026. Verificada el 22-11-2026; revalidación en esta sesión: pendiente. |
| C08 | Agentes de proyecto proj_* → conocimiento local | verificada | Declarado «verificada» el 22-11-2026. No se ha vuelto a comprobar en vivo el 27-11-2026. Verificada el 22-11-2026; revalidación en esta sesión: pendiente. |
| C09 | Herramientas físicas deterministas ↔ 6 proyectos | verificada | Declarado «verificada» el 22-11-2026. No se ha vuelto a comprobar en vivo el 27-11-2026. Verificada el 22-11-2026; revalidación en esta sesión: pendiente. |
| C10 | Maestro Cuántico (simulación clásica Qiskit) compartido por los proyectos | verificada | Declarado «verificada» el 22-11-2026. No se ha vuelto a comprobar en vivo el 27-11-2026. Verificada el 22-11-2026; revalidación en esta sesión: pendiente. |
| C11 | Matriz El Prat: 21 agentes en AGs-Core + app Streamlit propia | verificada | Declarado «verificada» el 22-11-2026. No se ha vuelto a comprobar en vivo el 27-11-2026. Verificada el 22-11-2026; revalidación en esta sesión: pendiente. |
| C12 | UCS ↔ memoria-cognitiva-ia | verificada | Declarado «verificada» el 22-11-2026. No se ha vuelto a comprobar en vivo el 27-11-2026. Verificada el 22-11-2026; revalidación en esta sesión: pendiente. |
| C13 | NNC + Ojo de Dios ↔ AGs-Core | verificada | Declarado «verificada» el 22-11-2026. No se ha vuelto a comprobar en vivo el 27-11-2026. Verificada el 22-11-2026; revalidación en esta sesión: pendiente. |
| C14 | OMNISCIENCE → pares LoRA → AGsGPT (fusi-n-carpeta, agsgpt-lora, red-neuronal-gpt-pytorch) | pendiente | Sigue pendiente, como ya decía el paquete el 22-11-2026. No se ha implementado ni verificado en esta sesión. |
| C15 | Línea gravedad / warp: gravedad (P003) ↔ pliegue (P001) ↔ control-tiempo-gravedad ↔ mei-rit-propulsion | pendiente | Sigue pendiente, como ya decía el paquete el 22-11-2026. No se ha implementado ni verificado en esta sesión. |
| C16 | Cadena Helio-3: helioatlas-helio3 → helio3-fusion-qmc-h3 → iqm-he3-anti-platform | pendiente | Sigue pendiente, como ya decía el paquete el 22-11-2026. No se ha implementado ni verificado en esta sesión. |
| C17 | Sensores NV: q-matrix-autonomous-control → sensores-cuanticos → neuroglyq | pendiente | Sigue pendiente, como ya decía el paquete el 22-11-2026. No se ha implementado ni verificado en esta sesión. |
| C18 | OMNISCIENCE Universal Matter ↔ nanotecnología (swcnt, nanocreativon, metanano) | pendiente | Sigue pendiente, como ya decía el paquete el 22-11-2026. No se ha implementado ni verificado en esta sesión. |
| C19 | Gemini como agente general de AGs-Core vía LiteLLM | pendiente | Sigue pendiente, como ya decía el paquete el 22-11-2026. No se ha implementado ni verificado en esta sesión. |
| C20 | DeepSeek local para agentes de AGs-Core | pendiente | Sigue pendiente, como ya decía el paquete el 22-11-2026. No se ha implementado ni verificado en esta sesión. |
| C21 | Gemini / NotebookLM como lector de este paquete | propuesta | Sigue como propuesta, como ya decía el paquete el 22-11-2026. |
| C22 | radar_app (núcleo AGsGPT local: memoria, planner, LoRA) | pendiente | Sigue pendiente, como ya decía el paquete el 22-11-2026. No se ha implementado ni verificado en esta sesión. |

El contenido interno de los cuadernos de NotebookLM no se ha leído (no se ha abierto NotebookLM). Para ese contenido se mantiene **Pendiente de contraste interno**.

## Cronología de 128 cuadernos de NotebookLM

Rango de creación, según la lista de Lázaro: 15 de abril de 2026, 15:11 (Europe/Madrid, CEST) — 26 de noviembre de 2026, 13:59 (Europe/Madrid, CET). Identificadores distintos: 128. Títulos distintos tras quitar espacios: 125.

Asignación por tema o título (nada inventado: si no hay un encaje claro, queda sin asignar): **119 asignados** a un bloque de los 20, **9 sin asignar**, **71 marcados como duplicados o repetidos** en 33 grupos (título idéntico, casi igual o backup). Un cuaderno puede estar asignado a un bloque y, a la vez, marcado como duplicado de otro.

Los enlaces a NotebookLM no se han comprobado en ventana privada. El identificador se deja tal como viene en la lista de Lázaro.

1. 2026-04-15 15:11 (Europe/Madrid, CEST) — The IQM-He3 Platform: A Quantum Integration Frontier — `notebooks/aeaf3559-a7b6-4a55-8eaf-86a8913a5107` — bloque: B02 (IQM-He3) — repo: [iqm-he3-anti-platform](https://github.com/canelonemf-byte/iqm-he3-anti-platform) — **duplicado: título casi igual (con n.º 2)**
2. 2026-04-16 13:53 (Europe/Madrid, CEST) — The IQM-He3 Platform: Quantum Metamaterials and Superfluid Integration — `notebooks/f1c447a3-6433-4dca-bd50-b9ce9fa9482d` — bloque: B02 (IQM-He3) — repo: [iqm-he3-anti-platform](https://github.com/canelonemf-byte/iqm-he3-anti-platform) — **duplicado: título casi igual (con n.º 1)**
3. 2026-04-16 22:21 (Europe/Madrid, CEST) — Anisotropic Metamaterials: Directional Thermal Flow Dynamics — `notebooks/8132c994-486a-431a-89ae-78a608c73d31` — bloque: B02 (IQM-He3) — repo: [iqm-he3-anti-platform](https://github.com/canelonemf-byte/iqm-he3-anti-platform)
4. 2026-04-21 22:54 (Europe/Madrid, CEST) — IQM-He3-Anti: The Convergence of Quantum Metamaterials and Antimateria — `notebooks/38d0c2f5-8bba-4db6-a67b-662c85962bd9` — bloque: B02 (IQM-He3) — repo: [iqm-he3-anti-platform](https://github.com/canelonemf-byte/iqm-he3-anti-platform) — **duplicado: título casi igual (con n.º 120)**
5. 2026-04-22 01:06 (Europe/Madrid, CEST) — The Quantum Blueprint: Visual Production Guide — `notebooks/dccf9c02-3f30-4fa6-ac28-13935bd20a91` — bloque: B19 (The Quantum Blueprint) — repo: [The-Quantum-Blueprint-Visual-Production-Guide](https://github.com/canelonemf-byte/The-Quantum-Blueprint-Visual-Production-Guide) — **duplicado: título casi igual (con n.º 118, n.º 119)**
6. 2026-04-23 16:42 (Europe/Madrid, CEST) — ApoQuadina: Open Science Blueprint for Lipoprotein(a) Control — `notebooks/dbed2d84-2e32-4434-8aac-89541d33e496` — bloque: B20 (Atlas e integración) — repo: [apoquadina-3](https://github.com/canelonemf-byte/apoquadina-3) — **duplicado: título casi igual (con n.º 7, n.º 63)**
7. 2026-04-24 09:33 (Europe/Madrid, CEST) — ApoQuadina-3: Rational Design for G4 Stabilization and Lp(a) Control — `notebooks/106ee824-b422-42a8-b4cc-d0aac948a642` — bloque: B20 (Atlas e integración) — repo: [apoquadina-3](https://github.com/canelonemf-byte/apoquadina-3) — **duplicado: título casi igual (con n.º 6, n.º 63)**
8. 2026-04-25 13:06 (Europe/Madrid, CEST) — Pantographix Shield: Fractal Mechanical Metamaterials — `notebooks/91f49388-0147-44fc-85b8-90cfc81ee2d8` — bloque: B15 (Cifrado e inmunidad) — repo: [pantographix-shield](https://github.com/canelonemf-byte/pantographix-shield) — **duplicado: título casi igual (con n.º 103)**
9. 2026-04-25 13:40 (Europe/Madrid, CEST) — CymaQuantum Resonator: The Acoustic-Photonic Quantum Interface — `notebooks/d06275ac-baf0-4439-82cb-3aa58977a4a7` — bloque: B12 (Topología, CymaQuantum y fractal) — repo: [cymaquantum-resonator](https://github.com/canelonemf-byte/cymaquantum-resonator) — **duplicado: título casi igual (con n.º 70)**
10. 2026-04-29 09:29 (Europe/Madrid, CEST) — The Llobregat Manifesto: A Global Seed for Humanity — `notebooks/764a1d04-253a-4e9d-8f95-a8b1bd18bd96` — bloque: B18 (Municipal El Prat) — repo: [matriz-el-prat](https://github.com/canelonemf-byte/matriz-el-prat)
11. 2026-04-30 23:39 (Europe/Madrid, CEST) — Project Helios-Aether: A Topological Quantum Computing Roadmap — `notebooks/86e093ea-c268-491a-959a-8aa915ee420a` — bloque: B12 (Topología, CymaQuantum y fractal) — repo: [quantum-topology-2026](https://github.com/canelonemf-byte/quantum-topology-2026)
12. 2026-05-02 12:42 (Europe/Madrid, CEST) — Manhattan Project 2.0: Jack Sarfatti Metric Engineering Blueprint — `notebooks/2fcaab47-5ed4-480a-8983-18ce7dd349f7` — bloque: B11 (Tiempo, gravedad y pliegue) — repo: [Convergencia-Tecnol-gica-El-Control-del-Tiempo-y-la-Gravedad](https://github.com/canelonemf-byte/Convergencia-Tecnol-gica-El-Control-del-Tiempo-y-la-Gravedad)
13. 2026-05-04 17:18 (Europe/Madrid, CEST) — Quantum Engineering: Master Simulation Script for Novel Projects — `notebooks/8441ef8d-9c4e-4d39-8dfe-f1d25dac517a` — bloque: B12 (Topología, CymaQuantum y fractal) — repo: [fractal-quantum-engineering](https://github.com/canelonemf-byte/fractal-quantum-engineering)
14. 2026-05-06 00:54 (Europe/Madrid, CEST) — Quantum Fusion: Materials Science and Atomic Design Perspectives — `notebooks/e3729d24-8cfb-4a2c-8771-21f4699bb3cd` — bloque: sin asignar — repo: —
15. 2026-05-10 00:21 (Europe/Madrid, CEST) — Controlled Drug Release Models for Alzheimer's and Parkinson's Treatments — `notebooks/9e907ac6-f91e-46af-a30c-6ae19aee2895` — bloque: B08 (Péptidos y neuro) — repo: [neuro-kinetic-parkinson-alzheimer](https://github.com/canelonemf-byte/neuro-kinetic-parkinson-alzheimer) — **duplicado: título casi igual (con n.º 104)**
16. 2026-05-12 23:52 (Europe/Madrid, CEST) — AtomVisor QX-1: Universal Quantum-Metamaterial Atomic Imaging Platform — `notebooks/8ae1860a-acea-4aea-aa22-52adddc7b9d0` — bloque: B10 (Sensores y LD-Chip) — repo: [atomvisor-microscopio-atomos](https://github.com/canelonemf-byte/atomvisor-microscopio-atomos) — **duplicado: título casi igual (con n.º 91)**
17. 2026-05-18 13:54 (Europe/Madrid, CEST) — Quantum Metamaterials and Effective Gravitational Metrics — `notebooks/4809847e-822f-43e7-b870-def599b1996f` — bloque: B11 (Tiempo, gravedad y pliegue) — repo: [Convergencia-Tecnol-gica-El-Control-del-Tiempo-y-la-Gravedad](https://github.com/canelonemf-byte/Convergencia-Tecnol-gica-El-Control-del-Tiempo-y-la-Gravedad)
18. 2026-05-20 22:41 (Europe/Madrid, CEST) — Q-MATRIX: AI-Driven Autonomous Tuning of 2D Quantum Materials — `notebooks/294fcc83-0286-4af8-ad6e-4eaf89bf06ab` — bloque: B17 (Plataforma IA) — repo: [Plataforma_Q-MATRIX](https://github.com/canelonemf-byte/Plataforma_Q-MATRIX) — **duplicado: título casi igual (con n.º 111)**
19. 2026-05-22 23:59 (Europe/Madrid, CEST) — Intelligent Synthesis and Chiral Separation of SWCNT Nanotubes — `notebooks/10918a25-2fbd-40f7-ab33-9152be6b8c66` — bloque: B13 (Fotónica y arquitectura cuántica) — repo: [swcnt-sintesis-quiral](https://github.com/canelonemf-byte/swcnt-sintesis-quiral) — **duplicado: título casi igual (con n.º 83)**
20. 2026-05-27 23:10 (Europe/Madrid, CEST) — Total Quantum Immunity: Integrated Cryptography and Metamaterials Architecture — `notebooks/01cbaffb-583f-4e3d-ae6a-a358e37411ba` — bloque: B15 (Cifrado e inmunidad) — repo: [total-quantum-immunity](https://github.com/canelonemf-byte/total-quantum-immunity) — **duplicado: título casi igual (con n.º 121)**
21. 2026-06-01 00:43 (Europe/Madrid, CEST) — The Lázaro–DeepSeek Hybrid Photonic Quantum Chip — `notebooks/3f33a0c4-35a2-4204-9d30-f3551f16c284` — bloque: B13 (Fotónica y arquitectura cuántica) — repo: [futuro-fotonica](https://github.com/canelonemf-byte/futuro-fotonica)
22. 2026-06-02 23:49 (Europe/Madrid, CEST) — Helium-3 Recovery: Lunar Regolith and Solar Wind Strategic Analysis — `notebooks/04dd47fa-503a-488d-9d2c-f4d9b5e72f47` — bloque: B01 (Helio-3 y QMC-H3) — repo: [Recolecci-n_de_Helio-3](https://github.com/canelonemf-byte/Recolecci-n_de_Helio-3) — **duplicado: título casi igual (con n.º 114)**
23. 2026-06-04 17:01 (Europe/Madrid, CEST) — QMC-H3 Reactor: Integrated Helium-3 Aneutronic Fusion Master Project — `notebooks/d5ce6215-be08-4652-8cc7-ad0b4f4f2a07` — bloque: B01 (Helio-3 y QMC-H3) — repo: [helio3-fusion-qmc-h3](https://github.com/canelonemf-byte/helio3-fusion-qmc-h3)
24. 2026-06-05 01:21 (Europe/Madrid, CEST) — MetaNO Quantum Patch v2 Blueprint and Implementation Roadmap — `notebooks/5a8ed420-f2d5-4949-9971-ae094c5c7589` — bloque: B06 (MetaNO) — repo: [metano-oxido-nitrico](https://github.com/canelonemf-byte/metano-oxido-nitrico) — **duplicado: título casi igual (con n.º 101, n.º 102)**
25. 2026-06-12 18:57 (Europe/Madrid, CEST) — Proyecto CERO-A: Green Ammonia Synthetic Fuel for Internal Combustion Engines — `notebooks/96b5f6dc-df43-4dc8-8a6f-b04fa4fb73e9` — bloque: B04 (CERO-A) — repo: [cero-a-amoniaco](https://github.com/canelonemf-byte/cero-a-amoniaco) — **duplicado: título casi igual (con n.º 108)**
26. 2026-06-16 20:37 (Europe/Madrid, CEST) — NeuroGlyQ: AI-Guided Quantum Precision Neuromodulation Foundation Document — `notebooks/8d4fa0b6-4a2d-44f1-9672-5911d05878f4` — bloque: B08 (Péptidos y neuro) — repo: [Plataforma-de-Neuromodulaci-n-de-Precisi-n-NeuroGlyQ](https://github.com/canelonemf-byte/Plataforma-de-Neuromodulaci-n-de-Precisi-n-NeuroGlyQ) — **duplicado: título casi igual (con n.º 105)**
27. 2026-06-19 11:58 (Europe/Madrid, CEST) — GlyD-QSense: Organic Quantum Sensor for High-Precision Thermal Metrology — `notebooks/8618ea58-62c8-40fe-944b-d6ef973cf2ff` — bloque: B10 (Sensores y LD-Chip) — repo: [Implementaci-n-del-Sensor-GlyD-QSense](https://github.com/canelonemf-byte/Implementaci-n-del-Sensor-GlyD-QSense) — **duplicado: título casi igual (con n.º 81)**
28. 2026-07-09 18:00 (Europe/Madrid, CEST) — QuantumSynovia MetaLub: Biomimetic Quantum Systems for Joint Regeneration — `notebooks/4e4212f4-e299-46c6-bd12-9520d0c7f3e0` — bloque: B05 (QSM) — repo: [quantumsynovia-metalub](https://github.com/canelonemf-byte/quantumsynovia-metalub) — **duplicado: título casi igual (con n.º 88, n.º 109)**
29. 2026-07-12 17:52 (Europe/Madrid, CEST) — El Ecosistema Cuántico Integrado y su Arquitectura Fractal — `notebooks/9178ace4-f0f2-4e66-942e-6eda4622c58f` — bloque: B12 (Topología, CymaQuantum y fractal) — repo: [ecosistema-cuantico-fractal](https://github.com/canelonemf-byte/ecosistema-cuantico-fractal) — **duplicado: título idéntico (con n.º 71)**
30. 2026-07-12 23:22 (Europe/Madrid, CEST) — Lázaro y el Futuro del Helio 3 — `notebooks/49ce725d-7b54-4c31-831d-d4d8dfb9ecc9` — bloque: B01 (Helio-3 y QMC-H3) — repo: [helio3-fusion-qmc-h3](https://github.com/canelonemf-byte/helio3-fusion-qmc-h3)
31. 2026-07-14 16:57 (Europe/Madrid, CEST) — Plataforma MetaNanoMicrobiota Quantum: Implementación Integral de Optimización Intestinal — `notebooks/4b7c8276-1f53-4f3c-a755-4ca64070fe8b` — bloque: B07 (Microbiota y nano) — repo: [metanano-microbiota-quantum](https://github.com/canelonemf-byte/metanano-microbiota-quantum) — **duplicado: título casi igual (con n.º 90)**
32. 2026-07-16 16:10 (Europe/Madrid, CEST) — Optimización de Eficiencia Fotónica y Algoritmo MRCO en Python — `notebooks/d654f69b-f309-4a78-8037-7fc7e1644918` — bloque: B13 (Fotónica y arquitectura cuántica) — repo: [futuro-fotonica](https://github.com/canelonemf-byte/futuro-fotonica)
33. 2026-07-16 20:09 (Europe/Madrid, CEST) — MEI-RIT: Propulsión de Iones con Yodo y Metasuperficies Optimizadas — `notebooks/6f494167-6144-43a3-b3f7-7f6fdd1a1170` — bloque: B03 (Propulsión MEI-RIT) — repo: [mei-rit-propulsion](https://github.com/canelonemf-byte/mei-rit-propulsion)
34. 2026-07-22 00:09 (Europe/Madrid, CEST) — CERO-N.Q. Quantum Essence: Documento Técnico de Formulación 3.0 — `notebooks/13c716f6-c0f5-4fb4-88f5-2dfaa12588d8` — bloque: sin asignar — repo: —
35. 2026-07-23 19:26 (Europe/Madrid, CEST) — Canelone.mf Research Edition: Entorno de Programación y Mitigación Cuántica — `notebooks/8494a3ec-d3b1-4ecb-ad0b-0325dc4cd921` — bloque: B13 (Fotónica y arquitectura cuántica) — repo: [Proyecto-Helios-Aether-Una_hoja_de_ruta_para_la_computacion_cuntica_topologica](https://github.com/canelonemf-byte/Proyecto-Helios-Aether-Una_hoja_de_ruta_para_la_computacion_cuntica_topologica)
36. 2026-07-26 17:00 (Europe/Madrid, CEST) — Logaritmo Evolutivo Cuántico-Nanotecnológico Lázaro López Paz — `notebooks/1ef5a58c-bd39-4074-a9ee-84ebf4cdce00` — bloque: B13 (Fotónica y arquitectura cuántica) — repo: [lecn-llp-evolucion-cuantica](https://github.com/canelonemf-byte/lecn-llp-evolucion-cuantica) — **duplicado: título casi igual (con n.º 87)**
37. 2026-07-27 15:49 (Europe/Madrid, CEST) — Logarithmus Biologicus Quanticus: Evaluación del Potencial Biológico Exoplanetario — `notebooks/54e827ad-0953-4d01-a845-0414ab39965b` — bloque: B14 (Hibridación FMO-IA) — repo: [logarithmus-biologicus-quanticus](https://github.com/canelonemf-byte/logarithmus-biologicus-quanticus) — **duplicado: título casi igual (con n.º 86)**
38. 2026-07-30 16:44 (Europe/Madrid, CEST) — Sensor Cuántico para Neurociencia y Cardiología: Diseño y Aplicación — `notebooks/f6ec9277-6740-4365-ba08-31b3d64ef8ac` — bloque: B10 (Sensores y LD-Chip) — repo: [sensores-cuanticos](https://github.com/canelonemf-byte/sensores-cuanticos) — **duplicado: título casi igual (con n.º 116)**
39. 2026-07-31 11:57 (Europe/Madrid, CEST) — Convergencia Tecnológica: El Control del Tiempo y la Gravedad — `notebooks/581439e6-07a9-4d09-9960-9fe8c3dd8d10` — bloque: B11 (Tiempo, gravedad y pliegue) — repo: [Convergencia-Tecnol-gica-El-Control-del-Tiempo-y-la-Gravedad](https://github.com/canelonemf-byte/Convergencia-Tecnol-gica-El-Control-del-Tiempo-y-la-Gravedad) — **duplicado: título casi igual (con n.º 69)**
40. 2026-08-05 10:08 (Europe/Madrid, CEST) — Fabricación e Integración de Péptidos Inteligentes — `notebooks/ebbc996b-f624-4ded-9db8-7e80fa311a28` — bloque: B08 (Péptidos y neuro) — repo: [peptidos-terapeuticos-ia](https://github.com/canelonemf-byte/peptidos-terapeuticos-ia) — **duplicado: título casi igual (con n.º 42, n.º 59)**
41. 2026-08-19 23:16 (Europe/Madrid, CEST) — Híbrido Cuántico-Biológico-inteligencia artificial para Dinámica FMO e IA — `notebooks/853f603a-25a6-4fc8-8e79-178d0b1f35fb` — bloque: B14 (Hibridación FMO-IA) — repo: [hibridacion-ia-biologica-fmo](https://github.com/canelonemf-byte/hibridacion-ia-biologica-fmo) — **duplicado: título casi igual (con n.º 79)**
42. 2026-08-26 15:06 (Europe/Madrid, CEST) — Revisión de proyectos 26_8_2026Péptidos Terapéuticos Asistida por Inteligencia Artificial — `notebooks/e21cbbde-c549-43eb-8f7b-96ada4b815e6` — bloque: B08 (Péptidos y neuro) — repo: [peptidos-terapeuticos-ia](https://github.com/canelonemf-byte/peptidos-terapeuticos-ia) — **duplicado: título casi igual (con n.º 40, n.º 59)**
43. 2026-08-26 15:57 (Europe/Madrid, CEST) — 26_8_2026/HelioAtlas: Innovaciones Cuánticas y Tecnológicas del Helio-3 — `notebooks/df30be26-8267-457e-a749-611caad1f5cf` — bloque: B01 (Helio-3 y QMC-H3) — repo: [Recolecci-n_de_Helio-3](https://github.com/canelonemf-byte/Recolecci-n_de_Helio-3) — **duplicado: título casi igual (con n.º 78)**
44. 2026-08-28 21:29 (Europe/Madrid, CEST) — Proyectos con vibración cuántica: El Protocolo de Evidencia Científica — `notebooks/0136c3dc-3170-487e-9d35-d3c886fba724` — bloque: B20 (Atlas e integración) — repo: [proyectos-cientificos](https://github.com/canelonemf-byte/proyectos-cientificos)
45. 2026-09-05 14:10 (Europe/Madrid, CEST) — Protocolo de Gestión Química y Operativa REMPLAST-Q — `notebooks/c6eacd6e-6994-45b3-aa35-3419bbe60861` — bloque: B20 (Atlas e integración) — repo: [Depuradora-microplasticos_REMPLAST-Q_-Micro-pl-sticos](https://github.com/canelonemf-byte/Depuradora-microplasticos_REMPLAST-Q_-Micro-pl-sticos) — **duplicado: título casi igual (con n.º 115)**
46. 2026-09-08 16:32 (Europe/Madrid, CEST) — Arquitectura y Viabilidad del Ordenador Híbrido No Binario — `notebooks/f1b4e818-54d5-400b-a0a0-9213ab0884a3` — bloque: B13 (Fotónica y arquitectura cuántica) — repo: [ordenador-hibrido-no-binario](https://github.com/canelonemf-byte/ordenador-hibrido-no-binario) — **duplicado: título casi igual (con n.º 100)**
47. 2026-09-15 11:06 (Europe/Madrid, CEST) — Sinfonía de Inteligencias: El Nexo Universal de Proyectos — `notebooks/adb3b7b8-7731-4762-9c6a-4facbd70a855` — bloque: B20 (Atlas e integración) — repo: [proyectos-cientificos](https://github.com/canelonemf-byte/proyectos-cientificos)
48. 2026-09-17 16:43 (Europe/Madrid, CEST) — Guía de Enlaces para Inteligencia Artificial — `notebooks/972185bd-5fa0-44cc-be2e-0a02f81b11e5` — bloque: B20 (Atlas e integración) — repo: [proyectos-cientificos](https://github.com/canelonemf-byte/proyectos-cientificos)
49. 2026-09-18 20:16 (Europe/Madrid, CEST) — Ecosistema Quantum Blueprint: Gobernanza, Seguridad y Simulación Cuántica — `notebooks/a1b60532-2cee-4e4a-afee-ea8cc7a1fd0b` — bloque: B19 (The Quantum Blueprint) — repo: [The-Quantum-Blueprint-Visual-Production-Guide](https://github.com/canelonemf-byte/The-Quantum-Blueprint-Visual-Production-Guide)
50. 2026-09-23 21:24 (Europe/Madrid, CEST) — NT-000_Publicacion_Zenodo — `notebooks/462f4b08-e1dd-47aa-a12d-8137a66dbbdd` — bloque: B17 (Plataforma IA) — repo: [NanoTubos-000_Computaci-n-con-nanotubos-avanzados](https://github.com/canelonemf-byte/NanoTubos-000_Computaci-n-con-nanotubos-avanzados)
51. 2026-09-25 17:47 (Europe/Madrid, CEST) — Despliegue de Herramientas de Descontaminación Petrolera en España — `notebooks/c8726c3a-f32b-4f90-a3f4-ee5dce9ca922` — bloque: B20 (Atlas e integración) — repo: [espana-sin-petroleo](https://github.com/canelonemf-byte/espana-sin-petroleo)
52. 2026-09-28 23:25 (Europe/Madrid, CEST) — Proyecto OMNI-K_Llp-l prat de llobregat: Arquitectura Universal de Diagnóstico y Multimodal Lázaro López Paz del Prat de Llobregat Barcelona España — `notebooks/2263c63e-8574-4060-8c5d-b73b550d69c4` — bloque: B08 (Péptidos y neuro) — repo: [omni-diagnostico-medico](https://github.com/canelonemf-byte/omni-diagnostico-medico) — **duplicado: título casi igual (con n.º 97)**
53. 2026-10-01 21:18 (Europe/Madrid, CEST) — Construcción de una Red Neuronal GPT en PyTorch — `notebooks/87eae6ac-3034-4ac5-933d-6ab27ec96af7` — bloque: B17 (Plataforma IA) — repo: [Construccion-de-una-Red-AGs_Core_v3](https://github.com/canelonemf-byte/Construccion-de-una-Red-AGs_Core_v3) — **duplicado: título idéntico (con n.º 68)**
54. 2026-10-10 23:15 (Europe/Madrid, CEST) — Validador de Espectros en Python — `notebooks/1627c794-5c08-47d3-a3fd-72eb5f765819` — bloque: sin asignar — repo: —
55. 2026-10-19 16:06 (Europe/Madrid, CEST) — Posicionamiento y escan De Anomalias en Mar Y tierra, Aereas — `notebooks/6d4a3870-f97b-4af3-85e4-7dfb843cb5ba` — bloque: B17 (Plataforma IA) — repo: [nnc](https://github.com/canelonemf-byte/nnc) — **duplicado: título casi igual (con n.º 106)**
56. 2026-10-26 22:42 (Europe/Madrid, CET) — Proyecto Matriz El Prat: Gobernanza, Finanzas y Servicios Municipales — `notebooks/0313f51e-758b-4d6d-80f1-2a29ce453165` — bloque: B18 (Municipal El Prat) — repo: [matriz-el-prat](https://github.com/canelonemf-byte/matriz-el-prat) — **duplicado: backup (con n.º 126)**
57. 2026-10-31 19:38 (Europe/Madrid, CET) — Procesador biológico Llp — `notebooks/c336bed6-de7f-4e07-9c48-b060e822c1b8` — bloque: sin asignar — repo: — — **duplicado: título idéntico (con n.º 107)**
58. 2026-11-10 13:39 (Europe/Madrid, CET) — 26_8_2026_Helio 3 proyectos — `notebooks/fcb254ad-9302-4678-9f98-e0754e62f567` — bloque: B01 (Helio-3 y QMC-H3) — repo: [helio3-fusion-qmc-h3](https://github.com/canelonemf-byte/helio3-fusion-qmc-h3)
59. 2026-11-10 13:42 (Europe/Madrid, CET) — 26_8_2026_pedtidos IA — `notebooks/fd78641b-d898-4324-bda8-6b4ab3aacd98` — bloque: B08 (Péptidos y neuro) — repo: [peptidos-terapeuticos-ia](https://github.com/canelonemf-byte/peptidos-terapeuticos-ia) — **duplicado: título casi igual (con n.º 40, n.º 42)**
60. 2026-11-10 13:47 (Europe/Madrid, CET) — ags-core-v — `notebooks/419cf1c5-f456-4bf4-9d26-5825a2c7ef68` — bloque: B17 (Plataforma IA) — repo: [ags-core_v3_6_1_final](https://github.com/canelonemf-byte/ags-core_v3_6_1_final) (antes ags-core-v3-5)
61. 2026-11-10 14:02 (Europe/Madrid, CET) — Algoritmo y logaritmos para encontrar vida en las estrellas — `notebooks/6d2fb69e-afc9-491c-a7ff-be727c3bd774` — bloque: B14 (Hibridación FMO-IA) — repo: [logarithmus-biologicus-quanticus](https://github.com/canelonemf-byte/logarithmus-biologicus-quanticus)
62. 2026-11-10 14:04 (Europe/Madrid, CET) — API seguridad — `notebooks/09ce7590-5d26-4759-b681-c6257b285fa5` — bloque: B15 (Cifrado e inmunidad) — repo: [api-seguridad-postcuantica](https://github.com/canelonemf-byte/api-seguridad-postcuantica)
63. 2026-11-10 14:13 (Europe/Madrid, CET) — ApoQuadina-3_Open — `notebooks/919fe451-4c63-4bfa-b560-3a1cd8999c91` — bloque: B20 (Atlas e integración) — repo: [apoquadina-3](https://github.com/canelonemf-byte/apoquadina-3) — **duplicado: título casi igual (con n.º 6, n.º 7)**
64. 2026-11-10 14:14 (Europe/Madrid, CET) — atlas0-zenodo — `notebooks/c2bbb2a5-518b-46ba-a0ae-5b2b2cb0cfce` — bloque: B13 (Fotónica y arquitectura cuántica) — repo: [Atlas0-ordenador2.6-x-10-](https://github.com/canelonemf-byte/Atlas0-ordenador2.6-x-10-)
65. 2026-11-10 14:15 (Europe/Madrid, CET) — Ayuntamiento del Prat_proyecto control (no vinculante) — `notebooks/ba2273bd-efb4-4938-933e-43d460525cbc` — bloque: B18 (Municipal El Prat) — repo: [matriz-el-prat](https://github.com/canelonemf-byte/matriz-el-prat)
66. 2026-11-10 14:18 (Europe/Madrid, CET) — Cifrado Inquebrantable — `notebooks/d44a74c6-1d78-481e-90b3-63ab4f874177` — bloque: B15 (Cifrado e inmunidad) — repo: [total-quantum-immunity](https://github.com/canelonemf-byte/total-quantum-immunity)
67. 2026-11-10 14:18 (Europe/Madrid, CET) — Computación con nanotubos avanzados — `notebooks/b6ebb942-e400-4077-8b94-854677667225` — bloque: B13 (Fotónica y arquitectura cuántica) — repo: [swcnt-sintesis-quiral](https://github.com/canelonemf-byte/swcnt-sintesis-quiral)
68. 2026-11-10 14:19 (Europe/Madrid, CET) — Construcción de una Red Neuronal GPT en PyTorch — `notebooks/5404477f-7acd-4a1e-ad28-d5d64ba5e7db` — bloque: B17 (Plataforma IA) — repo: [Construccion-de-una-Red-AGs_Core_v3](https://github.com/canelonemf-byte/Construccion-de-una-Red-AGs_Core_v3) — **duplicado: título idéntico (con n.º 53)**
69. 2026-11-10 14:21 (Europe/Madrid, CET) — Control tiempo y gravedad — `notebooks/472f3c53-c36e-4a00-8355-b840584fda93` — bloque: B11 (Tiempo, gravedad y pliegue) — repo: [Convergencia-Tecnol-gica-El-Control-del-Tiempo-y-la-Gravedad](https://github.com/canelonemf-byte/Convergencia-Tecnol-gica-El-Control-del-Tiempo-y-la-Gravedad) — **duplicado: título casi igual (con n.º 39)**
70. 2026-11-10 14:23 (Europe/Madrid, CET) — cymaquantun resonator — `notebooks/668ee019-1d23-402f-85de-3d7096b83fda` — bloque: B12 (Topología, CymaQuantum y fractal) — repo: [cymaquantum-resonator](https://github.com/canelonemf-byte/cymaquantum-resonator) — **duplicado: título casi igual (con n.º 9)**
71. 2026-11-10 14:26 (Europe/Madrid, CET) — El Ecosistema Cuántico Integrado y su Arquitectura Fractal — `notebooks/58cdd286-beee-4d27-9307-74e08d48ecbd` — bloque: B12 (Topología, CymaQuantum y fractal) — repo: [ecosistema-cuantico-fractal](https://github.com/canelonemf-byte/ecosistema-cuantico-fractal) — **duplicado: título idéntico (con n.º 29)**
72. 2026-11-10 14:34 (Europe/Madrid, CET) — España sin petróleo 1 — `notebooks/5f0f6c21-eb8d-439c-a64d-90b9eef8dc80` — bloque: B20 (Atlas e integración) — repo: [espana-sin-petroleo](https://github.com/canelonemf-byte/espana-sin-petroleo)
73. 2026-11-10 14:42 (Europe/Madrid, CET) — Fractal_Quantum_Engineering — `notebooks/169daed1-fd84-4a26-8297-706e80dae59d` — bloque: B12 (Topología, CymaQuantum y fractal) — repo: [fractal-quantum-engineering](https://github.com/canelonemf-byte/fractal-quantum-engineering)
74. 2026-11-10 14:43 (Europe/Madrid, CET) — Fractal_Quantum_Hardware — `notebooks/5a3406db-6aa4-4865-bc5b-db9fcf08709c` — bloque: B12 (Topología, CymaQuantum y fractal) — repo: [fractal-quantum-hardware](https://github.com/canelonemf-byte/fractal-quantum-hardware)
75. 2026-11-10 14:43 (Europe/Madrid, CET) — Future projects involving Dr. Jack Sarfatti — `notebooks/379a8173-13dc-4180-be32-68d7223b9852` — bloque: B11 (Tiempo, gravedad y pliegue) — repo: [Convergencia-Tecnol-gica-El-Control-del-Tiempo-y-la-Gravedad](https://github.com/canelonemf-byte/Convergencia-Tecnol-gica-El-Control-del-Tiempo-y-la-Gravedad)
76. 2026-11-10 14:48 (Europe/Madrid, CET) — futuro fotonica — `notebooks/9cc59a9e-e980-4ada-aa35-f0cf8aad0b90` — bloque: B13 (Fotónica y arquitectura cuántica) — repo: [futuro-fotonica](https://github.com/canelonemf-byte/futuro-fotonica)
77. 2026-11-10 14:49 (Europe/Madrid, CET) — Gen_Quantum_Arquitectura — `notebooks/7d4a1214-4666-436d-b6c7-5daf599abe9a` — bloque: B13 (Fotónica y arquitectura cuántica) — repo: [next-gen-quantum-architecture](https://github.com/canelonemf-byte/next-gen-quantum-architecture)
78. 2026-11-10 14:50 (Europe/Madrid, CET) — HelioAtlas — `notebooks/14ecf16f-5d74-4c1f-b348-4e3fea813275` — bloque: B01 (Helio-3 y QMC-H3) — repo: [Recolecci-n_de_Helio-3](https://github.com/canelonemf-byte/Recolecci-n_de_Helio-3) — **duplicado: título casi igual (con n.º 43)**
79. 2026-11-10 14:55 (Europe/Madrid, CET) — Híbridacion inteligencia artificial_biologica — `notebooks/4d1a9990-7134-40f0-b1d5-fb9805b1a7a9` — bloque: B14 (Hibridación FMO-IA) — repo: [hibridacion-ia-biologica-fmo](https://github.com/canelonemf-byte/hibridacion-ia-biologica-fmo) — **duplicado: título casi igual (con n.º 41)**
80. 2026-11-10 14:57 (Europe/Madrid, CET) — Híbridacion inteligencia mecanica cuántica 2 — `notebooks/c042dd0f-39ca-4121-9e7c-f02eb1331008` — bloque: B14 (Hibridación FMO-IA) — repo: [hibridacion-ia-biologica-fmo](https://github.com/canelonemf-byte/hibridacion-ia-biologica-fmo)
81. 2026-11-10 14:59 (Europe/Madrid, CET) — Implementación del Sensor GlyD-QSense — `notebooks/ca44dc0b-a5b1-4886-ae95-dde887fa404b` — bloque: B10 (Sensores y LD-Chip) — repo: [Implementaci-n-del-Sensor-GlyD-QSense](https://github.com/canelonemf-byte/Implementaci-n-del-Sensor-GlyD-QSense) — **duplicado: título casi igual (con n.º 27)**
82. 2026-11-10 15:01 (Europe/Madrid, CET) — inteligencia artificial agentes — `notebooks/156ad526-9ec7-41a3-81b0-424bb858753e` — bloque: B17 (Plataforma IA) — repo: [agsgpt](https://github.com/canelonemf-byte/agsgpt)
83. 2026-11-10 15:03 (Europe/Madrid, CET) — Intelligent Synthesis and Chiral — `notebooks/902deee8-7707-4371-b0b5-910340b5d9af` — bloque: B13 (Fotónica y arquitectura cuántica) — repo: [swcnt-sintesis-quiral](https://github.com/canelonemf-byte/swcnt-sintesis-quiral) — **duplicado: título casi igual (con n.º 19)**
84. 2026-11-10 15:06 (Europe/Madrid, CET) — La memoria cgnitiva IA — `notebooks/217da50e-3da0-48c4-b887-efc533c84518` — bloque: B17 (Plataforma IA) — repo: [memoria-cognitiva-ia](https://github.com/canelonemf-byte/memoria-cognitiva-ia)
85. 2026-11-10 15:06 (Europe/Madrid, CET) — LD_Chip — `notebooks/9b510dca-60da-446e-ba27-90b608112e66` — bloque: B13 (Fotónica y arquitectura cuántica) — repo: [Chip-cuantico-fotonico-hibrido-Lazarus_DeepSeek-LD-Chip](https://github.com/canelonemf-byte/Chip-cuantico-fotonico-hibrido-Lazarus_DeepSeek-LD-Chip)
86. 2026-11-10 15:07 (Europe/Madrid, CET) — Logarithmus Biologicus Quanticus — `notebooks/e6469403-b3e7-47c0-9800-42241d88b691` — bloque: B14 (Hibridación FMO-IA) — repo: [logarithmus-biologicus-quanticus](https://github.com/canelonemf-byte/logarithmus-biologicus-quanticus) — **duplicado: título casi igual (con n.º 37)**
87. 2026-11-10 15:09 (Europe/Madrid, CET) — Logaritmo Evolutivo Cuántico-Nanotecnológico — `notebooks/d5090fb6-f6ae-43dd-ae2c-ca5fca18ac28` — bloque: B13 (Fotónica y arquitectura cuántica) — repo: [lecn-llp-evolucion-cuantica](https://github.com/canelonemf-byte/lecn-llp-evolucion-cuantica) — **duplicado: título casi igual (con n.º 36)**
88. 2026-11-10 15:09 (Europe/Madrid, CET) — Lubricación_articular_QuantumSynovia_MetaLub_(QSM) — `notebooks/ca7d7044-793e-4b4a-a35c-b603bb415737` — bloque: B05 (QSM) — repo: [quantumsynovia-metalub](https://github.com/canelonemf-byte/quantumsynovia-metalub) — **duplicado: título casi igual (con n.º 28, n.º 109)**
89. 2026-11-10 15:10 (Europe/Madrid, CET) — mcp_grok_bridge — `notebooks/1dd4f792-a81b-4bbf-aaf0-6029fecd2ae6` — bloque: B17 (Plataforma IA) — repo: [agsgpt](https://github.com/canelonemf-byte/agsgpt)
90. 2026-11-10 15:12 (Europe/Madrid, CET) — MetaNanoMicrobiota_Quantum — `notebooks/e3e3ee0a-88aa-4f9f-b9a4-ed93d1504025` — bloque: B07 (Microbiota y nano) — repo: [metanano-microbiota-quantum](https://github.com/canelonemf-byte/metanano-microbiota-quantum) — **duplicado: título casi igual (con n.º 31)**
91. 2026-11-10 15:13 (Europe/Madrid, CET) — Microscopio para Átomos — `notebooks/85bee1a5-3726-4e42-bc2d-1f1d156ca288` — bloque: B10 (Sensores y LD-Chip) — repo: [atomvisor-microscopio-atomos](https://github.com/canelonemf-byte/atomvisor-microscopio-atomos) — **duplicado: título casi igual (con n.º 16)**
92. 2026-11-10 15:14 (Europe/Madrid, CET) — motor de aprendizage — `notebooks/4313e1fe-ec36-4476-973b-498ece389468` — bloque: B17 (Plataforma IA) — repo: [agsgpt](https://github.com/canelonemf-byte/agsgpt)
93. 2026-11-10 15:21 (Europe/Madrid, CET) — Motor_warp_ Jack sarfatti — `notebooks/bca4adb0-61a7-4fbe-884a-c0527a16a6ef` — bloque: B11 (Tiempo, gravedad y pliegue) — repo: [Convergencia-Tecnol-gica-El-Control-del-Tiempo-y-la-Gravedad](https://github.com/canelonemf-byte/Convergencia-Tecnol-gica-El-Control-del-Tiempo-y-la-Gravedad)
94. 2026-11-10 15:25 (Europe/Madrid, CET) — nanocreativon_formalismo — `notebooks/7a49e9ee-af02-4198-bce6-37ea8f40b8cb` — bloque: B14 (Hibridación FMO-IA) — repo: [nanocreativon-formalismo](https://github.com/canelonemf-byte/nanocreativon-formalismo)
95. 2026-11-10 15:30 (Europe/Madrid, CET) — NanoTubos-000_Publicacion_Zenodo — `notebooks/83cf5742-60c4-4ee2-9344-20928d8f0910` — bloque: B13 (Fotónica y arquitectura cuántica) — repo: [swcnt-sintesis-quiral](https://github.com/canelonemf-byte/swcnt-sintesis-quiral)
96. 2026-11-10 15:35 (Europe/Madrid, CET) — La convergencia de metasuperficies, mecánica cuántica y biotecnología — `notebooks/1d0b8ade-64bf-4b81-b542-d06b5c5f4b10` — bloque: sin asignar — repo: —
97. 2026-11-10 15:37 (Europe/Madrid, CET) — Omni-diagnostico-médico — `notebooks/94b7bffa-0239-4f4f-b90e-bef2c643b6cf` — bloque: B08 (Péptidos y neuro) — repo: [omni-diagnostico-medico](https://github.com/canelonemf-byte/omni-diagnostico-medico) — **duplicado: título casi igual (con n.º 52)**
98. 2026-11-10 15:45 (Europe/Madrid, CET) — OMNISCIENCE_PUBLICACION — `notebooks/5985e522-80ec-4b64-b503-ea8d8f0bf284` — bloque: B16 (OMNISCIENCE) — repo: [omniscience](https://github.com/canelonemf-byte/omniscience)
99. 2026-11-10 15:47 (Europe/Madrid, CET) — Ordenador cuántico — `notebooks/29bde543-cfd9-4207-93ed-6283c4fc226a` — bloque: B13 (Fotónica y arquitectura cuántica) — repo: [Proyecto-Helios-Aether-Una_hoja_de_ruta_para_la_computacion_cuntica_topologica](https://github.com/canelonemf-byte/Proyecto-Helios-Aether-Una_hoja_de_ruta_para_la_computacion_cuntica_topologica)
100. 2026-11-10 15:48 (Europe/Madrid, CET) — Ordenador híbrido 08 de septiembre 2026 — `notebooks/a115b6f1-d0b5-4ba0-9c74-66c82e59ea0b` — bloque: B13 (Fotónica y arquitectura cuántica) — repo: [ordenador-hibrido-no-binario](https://github.com/canelonemf-byte/ordenador-hibrido-no-binario) — **duplicado: título casi igual (con n.º 46)**
101. 2026-11-10 15:48 (Europe/Madrid, CET) — Oxido nitrico MetaNO Quantum Patch v2 — `notebooks/a8aef641-9fab-4692-a127-ace644a2b324` — bloque: B06 (MetaNO) — repo: [metano-oxido-nitrico](https://github.com/canelonemf-byte/metano-oxido-nitrico) — **duplicado: título casi igual (con n.º 24, n.º 102)**
102. 2026-11-10 15:49 (Europe/Madrid, CET) — Oxido nítrico proyecto — `notebooks/abb6ed5e-985e-46e0-a689-cef3ee4139a6` — bloque: B06 (MetaNO) — repo: [metano-oxido-nitrico](https://github.com/canelonemf-byte/metano-oxido-nitrico) — **duplicado: título casi igual (con n.º 24, n.º 101)**
103. 2026-11-10 15:50 (Europe/Madrid, CET) — Pantographix_Shield — `notebooks/2d33dbc5-644f-4117-939a-752cb1b91870` — bloque: B15 (Cifrado e inmunidad) — repo: [pantographix-shield](https://github.com/canelonemf-byte/pantographix-shield) — **duplicado: título casi igual (con n.º 8)**
104. 2026-11-10 15:51 (Europe/Madrid, CET) — Parkison y Alzeimer — `notebooks/fa2d926e-ff2d-4ed5-a658-9f6b35c3d8bd` — bloque: B08 (Péptidos y neuro) — repo: [neuro-kinetic-parkinson-alzheimer](https://github.com/canelonemf-byte/neuro-kinetic-parkinson-alzheimer) — **duplicado: título casi igual (con n.º 15)**
105. 2026-11-10 15:51 (Europe/Madrid, CET) — Plataforma de Neuromodulación NeuroGlyQ — `notebooks/b3f5ac07-962a-4cd8-b597-3b12a1f4cbe5` — bloque: B08 (Péptidos y neuro) — repo: [Plataforma-de-Neuromodulaci-n-de-Precisi-n-NeuroGlyQ](https://github.com/canelonemf-byte/Plataforma-de-Neuromodulaci-n-de-Precisi-n-NeuroGlyQ) — **duplicado: título casi igual (con n.º 26)**
106. 2026-11-10 15:52 (Europe/Madrid, CET) — Posicionamiento y escan Mar, UFO, tierra y Aereo — `notebooks/12fe245a-e57b-472f-b388-9f8d5b4a6264` — bloque: B17 (Plataforma IA) — repo: [nnc](https://github.com/canelonemf-byte/nnc) — **duplicado: título casi igual (con n.º 55)**
107. 2026-11-10 15:54 (Europe/Madrid, CET) — Procesador biológico Llp — `notebooks/703b2cf9-f4e8-4c4a-a85d-6f174a6d53b3` — bloque: sin asignar — repo: — — **duplicado: título idéntico (con n.º 57)**
108. 2026-11-10 15:55 (Europe/Madrid, CET) — Proyecto CERO-A - Combustión de Amoniaco — `notebooks/68b7681c-d719-4b54-8cae-0b747a006ca8` — bloque: B04 (CERO-A) — repo: [cero-a-amoniaco](https://github.com/canelonemf-byte/cero-a-amoniaco) — **duplicado: título casi igual (con n.º 25)**
109. 2026-11-10 15:56 (Europe/Madrid, CET) — Proyecto lubricación articulaciones humanas — `notebooks/b2c78548-fffc-4cba-bfba-3fe8668240cd` — bloque: B05 (QSM) — repo: [quantumsynovia-metalub](https://github.com/canelonemf-byte/quantumsynovia-metalub) — **duplicado: título casi igual (con n.º 28, n.º 88)**
110. 2026-11-10 15:58 (Europe/Madrid, CET) — Proyecto_propulsión_v1.1_MEI_RIT_ — `notebooks/50afd668-b884-4b07-80c1-f95396ba9c86` — bloque: B03 (Propulsión MEI-RIT) — repo: [mei-rit-propulsion](https://github.com/canelonemf-byte/mei-rit-propulsion)
111. 2026-11-10 15:58 (Europe/Madrid, CET) — Q-MATRIX_Autonomous_Control — `notebooks/513d2c5c-ed34-4f69-8010-6c7dd352abee` — bloque: B17 (Plataforma IA) — repo: [Plataforma_Q-MATRIX](https://github.com/canelonemf-byte/Plataforma_Q-MATRIX) — **duplicado: título casi igual (con n.º 18)**
112. 2026-11-10 15:59 (Europe/Madrid, CET) — Quantum_Topology_2026 — `notebooks/7df1b9e3-cf0d-44cb-9dc1-c892a15f775f` — bloque: B12 (Topología, CymaQuantum y fractal) — repo: [quantum-topology-2026](https://github.com/canelonemf-byte/quantum-topology-2026)
113. 2026-11-10 16:00 (Europe/Madrid, CET) — Reactor de fusión Helio-3 Español — `notebooks/7b31bb65-4209-4880-be91-5791175ae36d` — bloque: B01 (Helio-3 y QMC-H3) — repo: [helio3-fusion-qmc-h3](https://github.com/canelonemf-byte/helio3-fusion-qmc-h3)
114. 2026-11-10 16:01 (Europe/Madrid, CET) — Recolección_de_Helio-3 — `notebooks/7380248f-bfd4-41bd-837c-5a6e149e2a68` — bloque: B01 (Helio-3 y QMC-H3) — repo: [Recolecci-n_de_Helio-3](https://github.com/canelonemf-byte/Recolecci-n_de_Helio-3) — **duplicado: título casi igual (con n.º 22)**
115. 2026-11-10 16:02 (Europe/Madrid, CET) — REMPLAST-Q_ Micro plásticos — `notebooks/becbf9b5-6c0c-4bec-9e51-5c888b5c5508` — bloque: B20 (Atlas e integración) — repo: [Depuradora-microplasticos_REMPLAST-Q_-Micro-pl-sticos](https://github.com/canelonemf-byte/Depuradora-microplasticos_REMPLAST-Q_-Micro-pl-sticos) — **duplicado: título casi igual (con n.º 45)**
116. 2026-11-10 16:04 (Europe/Madrid, CET) — Sensor Cuántico para Neurociencia y Cardiología — `notebooks/60b0b0d2-f473-45ec-921a-8197bff2a3fd` — bloque: B10 (Sensores y LD-Chip) — repo: [sensores-cuanticos](https://github.com/canelonemf-byte/sensores-cuanticos) — **duplicado: título casi igual (con n.º 38)**
117. 2026-11-10 16:04 (Europe/Madrid, CET) — Sensores_Cuanticos — `notebooks/36ac825b-d357-49f6-b21a-5299ece307d6` — bloque: B10 (Sensores y LD-Chip) — repo: [sensores-cuanticos](https://github.com/canelonemf-byte/sensores-cuanticos)
118. 2026-11-10 16:05 (Europe/Madrid, CET) — Tecnología del futuro 2 The_Quantum_Blueprint — `notebooks/0c819289-89fd-477f-8e9b-0cdf56a2a28e` — bloque: B19 (The Quantum Blueprint) — repo: [The-Quantum-Blueprint-Visual-Production-Guide](https://github.com/canelonemf-byte/The-Quantum-Blueprint-Visual-Production-Guide) — **duplicado: título casi igual (con n.º 5, n.º 119)**
119. 2026-11-10 16:05 (Europe/Madrid, CET) — The Quantum Blueprint — `notebooks/48042a64-89db-4e52-a1e6-48da73fd1e5e` — bloque: B19 (The Quantum Blueprint) — repo: [The-Quantum-Blueprint-Visual-Production-Guide](https://github.com/canelonemf-byte/The-Quantum-Blueprint-Visual-Production-Guide) — **duplicado: título casi igual (con n.º 5, n.º 118)**
120. 2026-11-10 16:06 (Europe/Madrid, CET) — The_IQM-He3-Anti_Platform — `notebooks/4e67185d-8f92-4f53-b41a-b695ef45c366` — bloque: B02 (IQM-He3) — repo: [iqm-he3-anti-platform](https://github.com/canelonemf-byte/iqm-he3-anti-platform) — **duplicado: título casi igual (con n.º 4)**
121. 2026-11-10 16:08 (Europe/Madrid, CET) — Total Quantum Immunity — `notebooks/24f53074-8d41-411e-bc64-b8810833c1fa` — bloque: B15 (Cifrado e inmunidad) — repo: [total-quantum-immunity](https://github.com/canelonemf-byte/total-quantum-immunity) — **duplicado: título casi igual (con n.º 20)**
122. 2026-11-10 16:10 (Europe/Madrid, CET) — zenodo-Gitignore — `notebooks/90ceff27-cf2b-4c07-b742-737c8399ca19` — bloque: sin asignar — repo: —
123. 2026-11-11 20:58 (Europe/Madrid, CET) — Proyecto LázaroLp_Memorias bentov — `notebooks/829d78f8-3340-4277-ac2c-e1a8f28b0044` — bloque: sin asignar — repo: —
124. 2026-11-14 10:58 (Europe/Madrid, CET) — Batería para coches gasolina y diesel futurista — `notebooks/5291bf2e-a46a-4959-8b4e-83fc78c2bb64` — bloque: sin asignar — repo: —
125. 2026-11-19 11:47 (Europe/Madrid, CET) — Reciclaje de hojas del municipio — `notebooks/dcc77274-e956-40af-ab49-dd44ef2e1dc5` — bloque: B18 (Municipal El Prat) — repo: [ciclohoja-el-prat](https://github.com/canelonemf-byte/ciclohoja-el-prat)
126. 2026-11-19 19:38 (Europe/Madrid, CET) — BACKUP_MAESTRO_Proyecto_Matriz_El_Prat_v1.5.0 — `notebooks/37c26c25-d245-461a-9b08-430238378c5d` — bloque: B18 (Municipal El Prat) — repo: [matriz-el-prat](https://github.com/canelonemf-byte/matriz-el-prat) — **duplicado: backup (con n.º 56)**
127. 2026-11-22 13:49 (Europe/Madrid, CET) — Organizar todo los proyectos y dejarlo en abierto para todos los públicos — `notebooks/6e8af60a-ad54-4267-ac36-f0fc98c64bf6` — bloque: B20 (Atlas e integración) — repo: [proyectos-cientificos](https://github.com/canelonemf-byte/proyectos-cientificos) — **cuaderno anfitrión**
128. 2026-11-26 13:59 (Europe/Madrid, CET) — AURORA-REVERT v2.0: Posible terapia para revertir cierto porcentaje de la arteriosclerosis — `notebooks/df0414be-cd05-446c-8c9e-3c8db2aa9e7d` — bloque: B09 (AURORA-REVERT) — repo: [aurora-revert](https://github.com/canelonemf-byte/aurora-revert)

### Cuadernos sin asignar

No se les ha dado bloque ni repositorio porque el título no apunta con claridad a un repo de GitHub. Quedan pendientes de que Lázaro los sitúe, si quiere:

- n.º 14: Quantum Fusion: Materials Science and Atomic Design Perspectives (`notebooks/e3729d24-8cfb-4a2c-8771-21f4699bb3cd`)
- n.º 34: CERO-N.Q. Quantum Essence: Documento Técnico de Formulación 3.0 (`notebooks/13c716f6-c0f5-4fb4-88f5-2dfaa12588d8`)
- n.º 54: Validador de Espectros en Python (`notebooks/1627c794-5c08-47d3-a3fd-72eb5f765819`)
- n.º 57: Procesador biológico Llp (`notebooks/c336bed6-de7f-4e07-9c48-b060e822c1b8`) — **duplicado: título idéntico (con n.º 107)**
- n.º 96: La convergencia de metasuperficies, mecánica cuántica y biotecnología (`notebooks/1d0b8ade-64bf-4b81-b542-d06b5c5f4b10`)
- n.º 107: Procesador biológico Llp (`notebooks/703b2cf9-f4e8-4c4a-a85d-6f174a6d53b3`) — **duplicado: título idéntico (con n.º 57)**
- n.º 122: zenodo-Gitignore (`notebooks/90ceff27-cf2b-4c07-b742-737c8399ca19`)
- n.º 123: Proyecto LázaroLp_Memorias bentov (`notebooks/829d78f8-3340-4277-ac2c-e1a8f28b0044`)
- n.º 124: Batería para coches gasolina y diesel futurista (`notebooks/5291bf2e-a46a-4959-8b4e-83fc78c2bb64`)

## Notas de esta versión (27-11-2026)

- Las correcciones del grupo B, los `CITATION.cff` y el contenido inicial de ciclohoja-el-prat ya están en la rama por defecto de GitHub (autorizado con «sube»). No ha habido despliegue.
- Los PDF de nnc siguen pendientes: ni los metadatos ni el texto contienen «Lázaro López Paz», así que no se ha borrado el duplicado.
- No se ha creado ninguna routine (en el JSON de Lázaro aparece una revisión diaria a las 09:00, tarea `bf8d8a13-e860-421e-bd15-7fc8709a0c83`; no se ha programado).
- No se ha tocado NotebookLM ni Google Drive, ni se han cambiado permisos. La comprobación de «público de solo lectura, edición solo del propietario» en ventana privada queda para Lázaro.
- La posible clave de Hybrix, si era real, sigue en el historial de `ags-core_v3_6_1_final` (antes `ags-core-v3-5`) y hay que rotarla.

## Actualización del 17-12-2026

- Se añaden al anexo los dos repositorios públicos creados el 16-12-2026: `proyecto-cuantico-multiescala` y `complete-quantum-multiscale-repo-with-OAM-6G-7G-maestro_multiescala`, sin asignar a bloque (pendiente).
- `ags-core-v3-5` se renombró a `ags-core_v3_6_1_final`; se actualizan sus referencias y se conserva el nombre anterior como nota.
- Se detectan otros tres renombrados respecto del 27-11-2026, no modificados en esta actualización: `neuroglyq` → `Plataforma-de-Neuromodulaci-n-de-Precisi-n-NeuroGlyQ`, `q-matrix-autonomous-control` → `Plataforma_Q-MATRIX` y `quantum-blueprint` → `The-Quantum-Blueprint-Visual-Production-Guide`. Queda pendiente decidir si se actualizan.
- No se ha tocado NotebookLM ni Google Drive.

---

**Autoría:** Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de inteligencia artificial.

**ORCID:** [0000-0001-8601-1963](https://orcid.org/0000-0001-8601-1963)

**Sin afiliaciones institucionales.**

**Licencia de este índice:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
