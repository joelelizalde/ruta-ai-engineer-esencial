# Ruta AI Engineer — Edición esencial en español

Curso puente para convertir una biblioteca de **16 libros y 17 cursos** en un plan de **90 días** con dos itinerarios, tres proyectos de portfolio y una campaña de entrevistas.
Pensado para personas que ya trabajan y necesitan cambiar de empleo sin dejar de aprender: cada lección dice qué leer, qué construir, cómo medirlo y cuándo darlo por terminado.

No se compra nada nuevo. El contenido se apoya en los libros y cursos existentes y, para los huecos, en documentación oficial de Python, FastAPI, PostgreSQL, pgvector, Docker, Git, OpenTelemetry, OWASP, NIST, MCP, vLLM, Hugging Face y los proveedores de modelos. El texto, los ejemplos y los diagramas son originales: no reproducen el contenido de los libros.

## Qué incluye

- **21 lecciones** en **7 módulos** (3 lecciones y 1 evaluación por módulo).
- **Dos itinerarios explícitos** en cada lección: **solo libros** y **todo en uno**.
- **90 días** de calendario realista para quien trabaja: tres noches y un bloque de fin de semana, con dos semanas de amortiguación.
- **3 proyectos** de portfolio: un RAG con citas y evals, un agente con guardrails y un informe de serving/coste.
- **7 evaluaciones** de 4 preguntas con explicaciones y **21 ejercicios** aplicados.
- **21 diagramas originales** en SVG (flujo, capas, bucle, matriz, atención, latencia y barras).
- **68 términos** en el glosario, enlazados a la lección donde se desarrollan.
- Progreso en `localStorage`, modo claro/oscuro y buscador global con `⌘K` / `Ctrl+K`.
- Manual en PDF: `Ruta-AI-Engineer-Esencial.pdf` (**54 páginas**, 333 minutos de lectura).
- Tipografías locales (Fraunces + Inter), sin depender de Google Fonts.

## Los dos itinerarios

| | Solo libros | Todo en uno |
|---|---|---|
| Material | 8 libros núcleo; el resto como referencia | Cursos como prelectura + capítulos para profundidad |
| Tiempo | 10–12 h/semana | 8–10 h/semana |
| Ventaja | Profundidad y criterio propio | Mapa rápido y vocabulario nivelado |
| Riesgo | Falta de estructura externa | Confundir ver un curso con construir |
| Destino | 3 proyectos + entrevistas | 3 proyectos + entrevistas |

Cada lección incluye las dos rutas concretas, el entregable y el criterio de «terminado». No hay un itinerario superior: hay uno que encaja con tu tiempo y tus materiales.

## Calendario de 90 días

| Semana | Foco | Entregable |
|---|---|---|
| 01–02 | Diagnóstico y base: Python, APIs, SQL, Git, Docker | API con tests y contenedor |
| 03–04 | Núcleo LLM: transformer, prompting, elección de intervención | Prompt versionado y comparación de modelos |
| 05–06 | RAG: ingesta, chunking, retrieval híbrido y evals | RAG con citas y recall@5 medido |
| 07–08 | Agentes: herramientas, MCP, workflow y guardrails | Agente con permisos y aprobación humana |
| 09 | Evaluación, observabilidad y seguridad | Traza, SLO y registro de riesgos |
| 10 | Serving, latencia y coste | Informe de dos configuraciones |
| 11 | Portfolio: README, demo y casos escritos | Tres proyectos publicados |
| 12 | Entrevistas: CV, historias, system design y negociación | Campaña activa y mock interviews |

## Módulos

1. **Punto de partida** — tu biblioteca como temario, diagnóstico de seis preguntas, dos itinerarios y el contrato leer/construir/medir/contar.
2. **Base de ingeniería** — Python y APIs que aguantan, SQL y datos, Git/Docker/CI y reproducibilidad.
3. **Núcleo LLM** — qué ocurre dentro del transformer, prompting como contrato y cómo elegir entre prompt, RAG y fine-tuning.
4. **RAG y contexto** — pipeline y chunking, retrieval híbrido con filtros y reranking, context engineering y evaluación de RAG.
5. **Agentes y herramientas** — tool calling y MCP, workflow vs. agente vs. multiagente, guardrails y human-in-the-loop.
6. **Evaluación, observabilidad y seguridad** — evals y jueces, trazas/SLO/coste, OWASP LLM Top 10 y gobernanza.
7. **Producción, portfolio y empleo** — serving y coste, tres proyectos de portfolio, entrevistas, system design y negociación.

## Correspondencia con la biblioteca

| Módulo | Libros principales | Cursos |
|---|---|---|
| 01 | AI Engineering · LLM Engineer's Handbook · LLMOps · Software Engineer's Guidebook | AI Engineering · LLMOps · Software Engineer |
| 02 | Software Engineer's Guidebook · System Design Interview · DDIA · Fundamentals of Software Architecture | Software Engineer · System Design · Fundamentos de Arquitectura · Datos Intensivos |
| 03 | Build a Large Language Model · The Hundred-Page Language Models Book · Hands-On Large Language Models · AI Engineering | Construye un LLM · Modelos de Lenguaje · LLM en la práctica · AI Engineering |
| 04 | AI Engineering · Hands-On Large Language Models · Evals for AI Engineers | AI Engineering · LLM en la práctica · Evaluación de Sistemas de IA |
| 05 | Building Applications with AI Agents · AI Engineering · LLMOps | Agentes de IA · AI Engineering · LLMOps |
| 06 | Evals for AI Engineers · LLMOps · Designing Machine Learning Systems | Evaluación de Sistemas de IA · LLMOps · Diseño de Sistemas de ML |
| 07 | System Design Interview I y II · Staff Engineer · Software Engineer's Guidebook · LLMOps | System Design · Staff Engineer · Software Engineer · LLMOps |

Las fuentes oficiales de cada lección aparecen al final de la página y en el PDF. Cuando un libro y la documentación oficial difieren, prioriza tu medición y la documentación de la tecnología concreta.

## Estructura

```
index.html                          Portada, temario, biblioteca, itinerarios y calendario
rutaaim1l1.html … rutaaim7q.html    21 lecciones y 7 evaluaciones
glosario.html                       Glosario con búsqueda y filtro por letra
progreso.html                       Progreso por módulo
css/curso.css                       Diseño editorial responsive
js/curso.js                         Navegación, progreso, búsqueda y quizzes
assets/fonts/                       Tipografías locales
modulos/m01.py … m07.py             Contenido de cada módulo
contenido.py                        Reúne módulos, metadatos y glosario
build_site.py                       Generador del sitio
build_pdf.py                        Generador del PDF (WeasyPrint)
Ruta-AI-Engineer-Esencial.pdf
```

## Regenerar

```bash
python3 build_site.py          # solo el sitio
python3 build_site.py --pdf    # sitio + manual en PDF
```

El PDF se compone con WeasyPrint (probado con 70.x) a partir del mismo contenido y las mismas fuentes.

## Añadir o editar contenido

Cada módulo vive en `modulos/mNN.py` y expone un diccionario `MODULE`:

- `num`, `title`, `sub`.
- `lessons`: lista de lecciones con `id`, `lnum`, `title`, `minutes`, `lead`, `diagram`, `caption`, `sections`, `brief`, `keys`, `example`, `caution`, `route`, `sources`, `search`.
- `quiz`: `id`, `title`, `summary`, `questions`, `exercises`, `search`.

`route` contiene `books`, `all`, `build` y `done`. `sources` es una lista de libros, cursos y enlaces oficiales.

Los diagramas se declaran como tuplas: `("flow", [...])`, `("stack", [...])`, `("loop", [...])`, `("matrix", {...})`, `("attention", [...])`, `("curve", {...})`, `("latency", {...})` o `("bars", [...])`.
Al cambiar contenido, vuelve a ejecutar `build_site.py --pdf` para regenerar páginas y PDF.

## Atajos

| Tecla | Acción |
|---|---|
| ← / → | Lección anterior / siguiente |
| `C` | Marcar la página actual como completada |
| `/` o `⌘K` | Abrir el buscador |
| `Esc` | Cerrar buscador o menú |
| `?` | Recordatorio de atajos |

## Datos locales

El progreso y el tema se guardan solo en el navegador:

- `ruta_progress_v1`
- `ruta_theme`

El objeto global del curso es `window.RUTA`. No se envía nada a un servidor.

## Publicar en GitHub Pages

1. Crea un repositorio con el contenido de esta carpeta en la raíz.
2. **Settings → Pages → Deploy from a branch → main → / (root)**.
3. El sitio quedará en `https://<usuario>.github.io/<repositorio>/`.

No subas claves ni tokens al repositorio: el curso es estático y no necesita credenciales.

## Créditos

Basado en la biblioteca personal de 16 libros y 17 cursos sobre IA, LLM, machine learning, datos, arquitectura, system design y carrera. Los títulos y autores se citan en cada lección. Los huecos se cubren con documentación oficial; las cifras de mercado se presentan como señales, no como dogma.
