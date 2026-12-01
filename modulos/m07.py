MODULE = {
    "num": "07",
    "title": "Producción, portfolio y empleo",
    "sub": "Servir el sistema, demostrarlo y convertir el estudio en una oferta",
    "lessons": [
        {
            "id": "rutaaim7l1",
            "lnum": 1,
            "title": "Serving, latencia y coste",
            "minutes": 13,
            "lead": "Un sistema de IA no termina cuando la respuesta es buena: termina cuando responde a tiempo, a un coste sostenible y sin caerse. Serving es el conjunto de decisiones sobre dónde corre el modelo, cómo se agrupan las peticiones, cómo se cachea y cómo se mide. Es la parte que separa un notebook de un producto y la que más preguntas técnicas genera en una entrevista.",
            "diagram": ("latency", {"x": "carga", "y": "latencia"}),
            "caption": "Al aumentar la carga, la cola crece y la cola de latencia se dispara. El dimensionamiento se hace con percentiles y límites, no con la media.",
            "sections": [
                {
                    "h": "Dónde corre el modelo",
                    "p": [
                        "Un modelo propietario se consume como servicio: no gestionas GPUs, pero dependes del proveedor, de sus límites y de su precio. Un modelo abierto se puede ejecutar en tu infraestructura, lo que da control, privacidad y posibilidad de ajustar, a cambio de operar GPUs, actualizar motores y escalar. La decisión depende de datos, latencia, coste, cumplimiento y equipo disponible.",
                        "Para servir modelos abiertos, motores como vLLM o TGI implementan batching continuo, gestión de memoria de la caché KV y optimizaciones de atención. vLLM es popular por su rendimiento y su compatibilidad con la API de OpenAI; TGI es una alternativa madura. No lances un modelo con `transformers` y un servidor HTTP ingenuo si esperas concurrencia: el rendimiento será pobre y el coste por token, alto.",
                        "La cuantización reduce el tamaño y acelera la inferencia a cambio de una posible pérdida de calidad. Prueba la calidad en tu conjunto de evaluación antes de adoptarla. Un modelo cuantizado que responde peor puede ser más caro por tarea completada, aunque el token sea más barato. Mide siempre la tarea, no solo la velocidad.",
                    ],
                },
                {
                    "h": "Latencia: TTFT, tokens por segundo y colas",
                    "p": [
                        "En generación, la latencia se descompone en tiempo hasta el primer token (TTFT) y tiempo por token de salida. El primero determina la percepción de rapidez; el segundo, la duración total. El streaming mejora la percepción porque muestra texto mientras se genera, pero no reduce el tiempo total ni el coste. Úsalo cuando la experiencia lo justifique y maneja el fallo a mitad de respuesta.",
                        "El batching aumenta el rendimiento agregado porque procesa varias peticiones a la vez, pero puede aumentar la latencia individual. El batching continuo de vLLM mitiga parte del problema al admitir nuevas peticiones en cada paso. Aun así, necesitas límites de concurrencia, colas y timeouts. Sin ellos, una avalancha de peticiones convierte un servicio en una espera indefinida.",
                        "Mide en percentiles y por etapa: cola, prefill, decodificación, herramientas. Si el p99 se dispara, no mires solo el modelo; revisa el retrieval, la base de datos, el reranking y las llamadas externas. La latencia de un sistema de IA suele ser la suma de varias latencias, y la más lenta no siempre es la que parece.",
                    ],
                },
                {
                    "h": "Coste y capacidad",
                    "p": [
                        "El coste por token es una parte del coste. Suma tokens de entrada, salida, caché, reintentos, herramientas y revisión humana. Divide por tareas completadas con calidad aceptable. Un sistema que necesita tres reintentos y una revisión manual puede ser más caro que un modelo premium que acierta a la primera. Esta métrica es la que importa al negocio.",
                        "Aprovecha caché donde tenga sentido: respuestas frecuentes, embeddings de documentos estables, prefijos largos. Usa modelos pequeños para tareas simples y enruta a uno grande solo cuando haga falta. Reduce el contexto a lo necesario y comprime la evidencia. Cada una de estas palancas se mide con la misma disciplina que un cambio de prompt.",
                        "Para capacidad, estima peticiones por segundo, tokens por petición y margen de seguridad. Haz pruebas de carga con patrones realistas y observa cómo crece la cola. Un sistema que aguanta el doble de tráfico previsto con un p99 aceptable es más valioso que uno que solo funciona en la demo. Documenta los límites y el plan de escalado.",
                    ],
                },
            ],
            "brief": [
                "Elige servicio gestionado o modelo abierto según datos, coste, latencia y equipo",
                "vLLM/TGI aportan batching y gestión de KV; no sirvas con un HTTP ingenuo",
                "Mide TTFT, tokens por segundo y p95/p99 por etapa; el streaming no reduce el coste",
                "Calcula coste por tarea completada y prueba la capacidad con carga realista",
            ],
            "keys": [
                "El modelo más barato por token puede ser el más caro por tarea.",
                "El streaming mejora la percepción, no el tiempo total.",
                "El batching sube el rendimiento y puede subir la latencia individual.",
                "Mide la cola y las etapas externas, no solo la generación.",
                "Documenta límites, percentiles y plan de escalado.",
            ],
            "example": "Una startup usa el modelo más grande para clasificar tickets. El coste por ticket es de 0,04 € y la latencia p95 de 4 s. Al medir, descubre que el 80 % de los tickets son simples. Enruta los simples a un modelo pequeño y reserva el grande para los ambiguos. El coste baja un 70 % y el p95 a 1,2 s, con la misma calidad media.",
            "caution": "No optimices solo el precio por millón de tokens. Un modelo barato que falla y obliga a reintentar o revisar puede duplicar el coste real y erosionar la confianza.",
            "route": {
                "books": [
                    "LLMOps: capítulos de inferencia y coste.",
                    "Designing Machine Learning Systems: capítulos de serving y escalado.",
                    "AI Engineering: capítulo de inferencia y optimización.",
                ],
                "all": [
                    "Curso LLMOps, módulos de inferencia.",
                    "Curso Diseño de Sistemas de ML, módulo de serving.",
                    "Curso AI Engineering, módulo de producción.",
                ],
                "build": "Una prueba de carga con dos modelos, métricas de TTFT, p95 y coste por tarea, y una decisión documentada.",
                "done": "Puedes mostrar latencia y coste por tarea para dos configuraciones y justificar la elegida.",
            },
            "sources": [
                "Libros: LLMOps, Designing Machine Learning Systems, AI Engineering.",
                "Oficial: https://docs.vllm.ai/ · https://huggingface.co/docs/text-generation-inference/",
                "Rendimiento: https://opentelemetry.io/docs/specs/semconv/gen-ai/",
                "Cursos: LLMOps, Diseño de Sistemas de ML y AI Engineering.",
            ],
            "search": "serving latencia ttft tokens por segundo vllm batching cuantización coste capacidad",
        },
        {
            "id": "rutaaim7l2",
            "lnum": 2,
            "title": "El portfolio de tres proyectos",
            "minutes": 13,
            "lead": "Un portfolio no es una lista de cursos ni un GitHub con veinte repos abandonados. Es una narrativa breve con tres piezas que demuestran las habilidades del puesto: construir con modelos, medir con evals y operar con criterio. Cada pieza debe poder ejecutarse, explicarse y defenderse. La profundidad vence a la cantidad.",
            "diagram": ("stack", ["Proyecto ancla", "Variante RAG", "Variante agente", "Casos escritos", "Demo pública"]),
            "caption": "Un proyecto ancla profundo sostiene variantes y material de entrevista. No necesitas veinte proyectos; necesitas tres bien contados.",
            "sections": [
                {
                    "h": "El proyecto ancla",
                    "p": [
                        "Elige un dominio que puedas explicar y que tenga datos accesibles. Construye un RAG con citas sobre un corpus real, con ingesta, chunking, retrieval híbrido, evaluación y una API desplegada. Ese proyecto demuestra las habilidades centrales: datos, retrieval, prompting, evaluación, ingeniería y producto. Es el ancla del portfolio.",
                        "Documenta las decisiones, no solo el resultado. Por qué elegiste pgvector, cómo definiste los chunks, qué métricas usaste, qué probaste y qué falló. Incluye una tabla antes/después y una nota de limitaciones. Un README con decisiones y números vale más que mil líneas sin contexto. El entrevistador quiere ver cómo piensas, no solo qué tecnologías conoces.",
                        "Añade una demo pública y un conjunto de ejemplos. Si el evaluador no puede probarlo en cinco minutos, el proyecto pierde fuerza. Usa datos sintéticos o públicos si no puedes compartir los reales, y explica las limitaciones. Un proyecto pequeño que funciona es mejor que uno ambicioso que nunca se ejecutó.",
                    ],
                },
                {
                    "h": "Las dos variantes",
                    "p": [
                        "La segunda pieza puede ser un agente con herramientas y guardrails: un asistente que consulta una API, valida argumentos, limita acciones y pide aprobación para lo irreversible. Documenta el bucle, los límites, los tests de inyección y el coste por tarea. Demuestra que sabes dar capacidad de acción sin regalar el control.",
                        "La tercera pieza puede ser una comparación de serving y coste: el mismo sistema con dos modelos o dos configuraciones, midiendo TTFT, p95, tokens y coste por tarea. O una contribución a un proyecto abierto, o un análisis de evaluación de un sistema existente. Elige la que cubra el hueco de tu perfil y la que puedas defender con datos.",
                        "No hagas tres proyectos que repitan lo mismo. Busca complementariedad: uno demuestra profundidad en retrieval, otro en agentes, otro en operación. Si tu experiencia previa es en datos, usa el ancla para mostrar producto; si es en backend, usa el agente para mostrar evaluación. El portfolio debe contar una historia coherente con el rol que buscas.",
                    ],
                },
                {
                    "h": "Cómo se presenta",
                    "p": [
                        "Estructura cada proyecto en seis bloques: problema, restricciones, alternativas, decisión, resultado y siguiente paso. Cuantifica cuando puedas: recall, latencia, coste, tasa de éxito. Reconoce lo que no mediste y lo que falló. La honestidad con límites genera más confianza que una lista de éxitos perfectos.",
                        "Publica un caso escrito por proyecto, de una a dos páginas, con un diagrama y las métricas clave. Enlaza el repositorio, la demo y el caso desde tu perfil. Adapta el orden según la oferta: si piden RAG, el ancla primero; si piden agentes, la variante primero. No envíes el mismo portfolio genérico a todas las empresas.",
                        "Mantén el portfolio vivo. Actualiza dependencias, arregla el despliegue, añade un caso nuevo cuando aprendas algo. Un repositorio roto en la primera página es peor que no tenerlo. Si no puedes mantener tres, mantén uno excelente y dos notas técnicas bien escritas. La calidad de la evidencia importa más que la cantidad.",
                    ],
                },
            ],
            "brief": [
                "Tres piezas complementarias: RAG profundo, agente con guardrails y serving/coste",
                "Cada proyecto documenta problema, decisiones, métricas, fallos y límites",
                "Demo pública ejecutable en cinco minutos y caso escrito de una a dos páginas",
                "Adapta el orden y el énfasis a la oferta; mantén el portfolio vivo",
            ],
            "keys": [
                "Profundidad sobre cantidad: tres proyectos defendibles superan a veinte demos.",
                "El README con decisiones y métricas es parte del producto.",
                "Una demo que no se puede ejecutar no cuenta como evidencia.",
                "Cubre huecos complementarios, no repitas la misma habilidad.",
                "Reconoce límites y fallos; la honestidad es una señal de seniority.",
            ],
            "example": "Una candidata tiene un RAG sobre normativa, un agente de soporte con aprobación humana y un informe de serving con dos modelos. En la entrevista, el entrevistador elige el agente y pregunta por el coste. Ella muestra la traza, el límite de pasos y la tabla de coste por tarea. La conversación se centra en decisiones, no en tecnologías. Recibe la oferta.",
            "caution": "No inventes métricas ni copies resultados de un tutorial. Si no mediste, dilo y explica cómo lo harías. Una cifra falsa descubierta en una entrevista destruye toda la credibilidad del portfolio.",
            "route": {
                "books": [
                    "The Software Engineer's Guidebook: capítulos de carrera y portfolio.",
                    "Staff Engineer: capítulos de impacto y comunicación.",
                    "AI Engineering: capítulos de aplicación y evaluación.",
                ],
                "all": [
                    "Curso Software Engineer, módulos de carrera.",
                    "Curso Staff Engineer, módulos de impacto.",
                    "Curso AI Engineering, módulos de proyecto.",
                ],
                "build": "Tres repositorios con README, demo, métricas y caso escrito; un perfil que los enlace.",
                "done": "Un evaluador puede entender, ejecutar y discutir tus tres proyectos en menos de quince minutos.",
            },
            "sources": [
                "Libros: The Software Engineer's Guidebook (Gergely Orosz), Staff Engineer (Will Larson), AI Engineering.",
                "Oficial: https://docs.github.com/ · https://pages.github.com/",
                "Documentación: https://www.writethedocs.org/guide/ para README y casos.",
                "Cursos: Software Engineer, Staff Engineer y AI Engineering.",
            ],
            "search": "portfolio proyectos rag agente serving readme demo métricas entrevista",
        },
        {
            "id": "rutaaim7l3",
            "lnum": 3,
            "title": "Entrevistas, system design y negociación",
            "minutes": 13,
            "lead": "El objetivo del curso no es saber más, sino cambiar de empleo. Eso exige una campaña: CV adaptado, historias de proyecto, práctica de coding y system design, y una conversación de compensación informada. La preparación se diseña como un proyecto con entregables y fechas, no como una esperanza.",
            "diagram": ("flow", ["CV", "Screen", "Coding", "Diseño", "Oferta"]),
            "caption": "El proceso es un embudo: cada etapa filtra y cada una se prepara por separado. La historia de tus proyectos es el hilo conductor.",
            "sections": [
                {
                    "h": "CV e historias",
                    "p": [
                        "Un CV para AI engineer debe mostrar evidencia, no adjetivos. En lugar de «apasionado por la IA», escribe «construí un RAG sobre 2 000 documentos con recall@5 del 84 % y p95 de 1,8 s; desplegado con Docker y CI». Cada línea responde a una pregunta: qué problema, qué hiciste, qué resultado. Adapta las tres primeras líneas a la oferta.",
                        "Prepara seis historias con la estructura situación, tarea, acción, resultado y aprendizaje. Cubre un proyecto técnico, un fallo, un conflicto, una decisión bajo incertidumbre, un aprendizaje rápido y un impacto medible. Ensáyalas en voz alta, en dos minutos y en cinco. La misma historia debe funcionar para «háblame de un proyecto» y para «cuéntame un fallo».",
                        "El portfolio y el CV deben contar la misma historia. Si el CV dice RAG y el portfolio muestra un agente, el entrevistador se confunde. Elige un rol objetivo y ordena la evidencia alrededor de él. No intentes parecer experto en todo; parecer claro y profundo en lo que el puesto pide.",
                    ],
                },
                {
                    "h": "Coding y system design",
                    "p": [
                        "La parte de coding suele evaluar fundamentos: estructuras de datos, SQL, APIs, tests y depuración. Practica con problemas de dificultad media y, sobre todo, escribe código legible mientras explicas. En un puesto de AI engineer, también pueden pedirte implementar chunking, calcular similitud, parsear una respuesta o diseñar un esquema. La claridad vence a la velocidad.",
                        "En system design, usa un marco estable: requisitos funcionales, requisitos no funcionales, estimaciones, API, datos, modelo, evaluación, serving, coste y seguridad. Para un sistema RAG, discute ingesta, índice, retrieval, citas, evaluación y actualización. Para un agente, discute herramientas, estado, límites, aprobación humana y observabilidad. Empieza simple y añade complejidad cuando el entrevistador la pida.",
                        "Practica con un reloj y con otra persona. Dibuja el diagrama, explica los trade-offs y reconoce lo que no sabes. El entrevistador no busca una arquitectura perfecta; busca que puedas razonar bajo restricciones, priorizar y comunicar. Los libros de System Design Interview y Fundamentals of Software Architecture te dan el vocabulario y los patrones.",
                    ],
                },
                {
                    "h": "Oferta y negociación",
                    "p": [
                        "Investiga el rango del puesto en tu mercado y en tu nivel. No negocies solo el salario: considera bonus, equity, formación, flexibilidad y fecha de inicio. Ten una cifra objetivo y una cifra mínima, y no las confundas. Si te preguntan expectativas demasiado pronto, pide el rango del puesto o da un intervalo informado por datos.",
                        "La negociación se apoya en alternativas. Sigue aplicando aunque tengas una oferta; una sola oferta reduce tu poder. Sé profesional y honesto: no inventes ofertas competidoras. Pide por escrito la propuesta completa, aclara las condiciones y negocia con argumentos de valor, no con urgencia emocional.",
                        "Los primeros noventa días importan tanto como la entrevista. Llega con un plan: entender el producto, los datos, las métricas y el equipo; entregar una mejora pequeña y visible; documentar lo aprendido. Un plan de 30-60-90 días demuestra madurez y te ayuda a empezar con foco. El curso termina aquí, pero el aprendizaje continúa en el trabajo.",
                    ],
                },
            ],
            "brief": [
                "CV con evidencia: problema, acción, resultado y métrica en cada línea",
                "Seis historias STAR que cubran proyecto, fallo, conflicto y aprendizaje",
                "System design con marco: requisitos, datos, modelo, evaluación, serving, coste y seguridad",
                "Negocia con rango, alternativas y condiciones por escrito; planifica los primeros 90 días",
            ],
            "keys": [
                "El CV compite por atención: pon la evidencia en las primeras líneas.",
                "Una historia bien contada vale más que una lista de tecnologías.",
                "En system design, empieza simple y justifica cada complejidad.",
                "Negocia con datos y alternativas, no con presión.",
                "Los primeros 90 días son parte de la transición; llega con un plan.",
            ],
            "example": "Un candidato llega a la entrevista final con tres historias y un portfolio. Cuando le preguntan por un fallo, cuenta cómo su RAG citaba documentos obsoletos, cómo añadió versiones y filtros, y cómo midió la mejora. El entrevistador ve a alguien que depura con evidencia. La oferta llega con un nivel superior al inicial porque la conversación se centró en impacto.",
            "caution": "No memorices respuestas hasta que suenen artificiales. Los entrevistadores detectan guiones rígidos. Practica la estructura, pero adapta el contenido a la pregunta y al contexto de la empresa.",
            "route": {
                "books": [
                    "System Design Interview: capítulos de framework y escalabilidad.",
                    "System Design Interview Vol. 2: casos prácticos.",
                    "Staff Engineer: capítulos de influencia y comunicación.",
                    "The Software Engineer's Guidebook: capítulos de entrevistas y carrera.",
                ],
                "all": [
                    "Curso System Design, módulos de framework y casos.",
                    "Curso Staff Engineer, módulos de comunicación.",
                    "Curso Software Engineer, módulos de carrera.",
                ],
                "build": "Un CV de una página, seis historias STAR, dos mock interviews y un plan de 30-60-90 días.",
                "done": "Puedes defender tu portfolio y diseñar un sistema RAG o de agentes en 45 minutos con trade-offs.",
            },
            "sources": [
                "Libros: System Design Interview Vol. 1 y 2 (Alex Xu), Staff Engineer (Will Larson), The Software Engineer's Guidebook (Gergely Orosz).",
                "Oficial: https://www.levels.fyi/ (datos de compensación) y guías de entrevistas de las empresas.",
                "Práctica: https://github.com/donnemartin/system-design-primer",
                "Cursos: System Design, Staff Engineer y Software Engineer.",
            ],
            "search": "entrevista cv portfolio system design negociación oferta 30-60-90 empleo",
        },
    ],
    "quiz": {
        "id": "rutaaim7q",
        "title": "Cierre del módulo 07",
        "summary": [
            "Serving decide dónde corre el modelo, cómo se agrupa y cuánto cuesta por tarea.",
            "El portfolio se construye con tres piezas complementarias, documentadas y ejecutables.",
            "La búsqueda de empleo es un embudo con CV, historias, coding, diseño y negociación.",
            "El plan de 30-60-90 días convierte la oferta en una transición sostenible.",
        ],
        "questions": [
            {
                "q": "¿Qué mide el coste por tarea completada?",
                "options": [
                    "Solo el precio por millón de tokens de entrada",
                    "El gasto total de completar una tarea con calidad aceptable, incluidos reintentos y revisión",
                    "El número de usuarios registrados",
                    "La velocidad de la GPU",
                ],
                "answer": 1,
                "why": "La métrica relevante incluye tokens, herramientas, reintentos y trabajo humano necesario para un resultado aceptable.",
            },
            {
                "q": "¿Qué debe incluir el README de un proyecto de portfolio?",
                "options": [
                    "Solo capturas de pantalla",
                    "Problema, decisiones, métricas, cómo ejecutarlo y límites",
                    "Una lista de cursos vistos",
                    "El código fuente completo sin explicación",
                ],
                "answer": 1,
                "why": "El README demuestra criterio y permite que otra persona reproduzca y evalúe el proyecto.",
            },
            {
                "q": "¿Cuál es un buen marco para system design de un RAG?",
                "options": [
                    "Empezar por el modelo más grande y añadir componentes al azar",
                    "Requisitos, datos, índice, retrieval, evaluación, serving, coste y seguridad",
                    "Hablar solo de embeddings",
                    "Evitar los trade-offs para no equivocarse",
                ],
                "answer": 1,
                "why": "El marco cubre el sistema completo y permite razonar sobre restricciones y compensaciones.",
            },
            {
                "q": "¿Cómo se negocia una oferta con criterio?",
                "options": [
                    "Aceptando la primera cifra para no parecer difícil",
                    "Con rango investigado, alternativas reales y condiciones por escrito",
                    "Inventando ofertas competidoras",
                    "Negociando solo el título del puesto",
                ],
                "answer": 1,
                "why": "La información, las alternativas y la claridad de condiciones dan poder real sin recurrir a tácticas deshonestas.",
            },
        ],
        "exercises": [
            "Reescribe tu CV con tres líneas de evidencia medida y adáptalo a una oferta real.",
            "Prepara seis historias STAR y grábate contando dos de ellas en dos minutos.",
            "Haz un mock de system design para un RAG y otro para un agente; pide feedback.",
        ],
        "search": "serving portfolio entrevista cv system design negociación oferta 30-60-90",
    },
}
