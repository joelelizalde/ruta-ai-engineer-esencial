MODULE = {
    "num": "06",
    "title": "Evaluación, observabilidad y seguridad",
    "sub": "Medir lo que importa y poder reconstruir lo que falla",
    "lessons": [
        {
            "id": "rutaaim6l1",
            "lnum": 1,
            "title": "Evals: convertir calidad en pruebas",
            "minutes": 13,
            "lead": "Sin evaluación, cada cambio en un sistema de IA es una apuesta. Las evals convierten «parece mejor» en una comparación reproducible: un conjunto de casos, una métrica y un criterio de éxito. No eliminan el juicio humano, pero lo hacen explícito, repetible y acumulable. Es la habilidad que más separa a un entusiasta de un ingeniero.",
            "diagram": ("loop", ["Casos", "Ejecutar", "Puntuar", "Analizar"]),
            "caption": "El ciclo de evaluación no termina: los fallos reales alimentan nuevos casos y el conjunto se vuelve más representativo.",
            "sections": [
                {
                    "h": "El conjunto de casos",
                    "p": [
                        "Un conjunto de evaluación empieza pequeño y crece con los fallos. Reúne preguntas fáciles, difíciles, ambiguas, sin respuesta, con datos sucios y adversarias. Cada caso debe tener una entrada, un resultado esperado o un criterio, y metadatos que permitan agruparlo. Veinte casos bien elegidos valen más que doscientos generados al azar sin revisar.",
                        "Distingue entre casos de regresión y casos de exploración. Los de regresión protegen lo que ya funciona; los de exploración buscan fallos nuevos. Ejecuta los primeros en cada cambio y revisa los segundos periódicamente. Si un fallo de producción no se convierte en un caso, volverá a ocurrir y nadie lo detectará hasta que un usuario se queje.",
                        "El conjunto debe ser representativo del uso real, no de lo que sabes responder. Incluye las preguntas que la gente hace de verdad, con sus errores, abreviaturas y contexto incompleto. Si solo pruebas con preguntas limpias, tu sistema parecerá mejor de lo que es. La evaluación honesta incomoda; por eso es valiosa.",
                    ],
                },
                {
                    "h": "Métricas y jueces",
                    "p": [
                        "Elige la métrica según la tarea. Para clasificación, exactitud y matriz de confusión. Para extracción, coincidencia de campos y validez del esquema. Para RAG, recall, fidelidad, relevancia y citas. Para agentes, éxito de la tarea, pasos, coste y acciones inseguras. Para generación abierta, rúbricas con criterios explícitos. Una métrica única esconde lo que importa.",
                        "Los jueces automáticos usan un modelo para puntuar salidas según una rúbrica. Aportan escala y velocidad, pero heredan sesgos: prefieren respuestas largas, formatos familiares o su propio estilo. Calíbralos contra un conjunto evaluado por personas, mide el acuerdo y revisa los desacuerdos. Un juez sin calibrar es una opinión con API.",
                        "Combina métricas automáticas con revisión humana muestreada. Las automáticas detectan regresiones obvias; la revisión humana descubre problemas de criterio que ninguna rúbrica captura. Documenta la rúbrica, los ejemplos y las decisiones. La evaluación es un artefacto del proyecto, no un script secreto que solo entiende su autor.",
                    ],
                },
                {
                    "h": "Offline, online y significancia",
                    "p": [
                        "La evaluación offline se ejecuta antes de desplegar, con un conjunto fijo. Es rápida, barata y reproducible, pero puede no reflejar el tráfico real. La evaluación online mide con usuarios: experimentos A/B, feedback, tasas de aceptación, abandono y correcciones. Ambas son necesarias; la primera protege, la segunda descubre.",
                        "No te obsesiones con diferencias pequeñas. Si un cambio sube la métrica del 71 % al 73 % con veinte casos, probablemente sea ruido. Aumenta el conjunto, repite ejecuciones y usa intervalos de confianza cuando puedas. La evaluación sirve para decidir, y una decisión basada en ruido es peor que no decidir.",
                        "Integra las evals en CI. Un pull request que cambia un prompt o un modelo debe ejecutar el conjunto y mostrar el diff de métricas. Si el coste es alto, ejecuta un subconjunto rápido en cada cambio y el completo antes de desplegar. La cultura de evaluación se construye con automatización y con revisión, no con buena voluntad.",
                    ],
                },
            ],
            "brief": [
                "Un conjunto pequeño, representativo y creciente supera a uno grande y arbitrario",
                "Cada tarea tiene su métrica; no reduzcas calidad a un único número",
                "Los jueces automáticos se calibran contra humanos y se revisan en los desacuerdos",
                "Combina evaluación offline y online, e intégrala en CI",
            ],
            "keys": [
                "Todo fallo real debe convertirse en un caso de evaluación.",
                "Mide la tarea completa, no solo la parte fácil de instrumentar.",
                "Un juez sin calibrar es una opinión con API.",
                "Diferencias pequeñas con pocos casos suelen ser ruido.",
                "Las evals en CI convierten la calidad en una propiedad del repositorio.",
            ],
            "example": "Un equipo cambia el prompt para que las respuestas sean más cálidas. La métrica de satisfacción sube, pero la de fidelidad baja porque el modelo añade frases no respaldadas. Al separar métricas, descubren el trade-off y ajustan la instrucción para mantener el tono sin inventar. Sin evaluación separada, habrían desplegado una regresión invisible.",
            "caution": "No evalúes con el mismo conjunto que usaste para diseñar el prompt y luego lo llames generalización. Reserva casos que no hayas visto durante el desarrollo y úsalos solo para la decisión final.",
            "route": {
                "books": [
                    "Evals for AI Engineers: capítulos 1–3, diseño y métricas.",
                    "AI Engineering: capítulo de evaluación.",
                    "LLM Engineer's Handbook: capítulos de evaluación.",
                ],
                "all": [
                    "Curso Evaluación de Sistemas de IA, módulos 1–2.",
                    "Curso AI Engineering, módulo de evaluación.",
                    "Curso LLM Engineer, módulo de evaluación.",
                ],
                "build": "Un runner de evals con veinte casos, dos métricas y un informe que compare dos versiones.",
                "done": "Puedes mostrar una regresión detectada antes de desplegar y el caso que la cubre.",
            },
            "sources": [
                "Libros: Evals for AI Engineers (Shankar y Husain), AI Engineering, LLM Engineer's Handbook.",
                "Oficial: https://github.com/openai/evals · https://docs.ragas.io/",
                "Pruebas: https://docs.pytest.org/",
                "Cursos: Evaluación de Sistemas de IA, AI Engineering y LLM Engineer.",
            ],
            "search": "evals evaluación golden set métricas jueces offline online regresión ci",
        },
        {
            "id": "rutaaim6l2",
            "lnum": 2,
            "title": "Observabilidad, trazas y SLO",
            "minutes": 12,
            "lead": "En producción no basta con saber que el sistema está caído. Necesitas reconstruir qué pasó en una petición concreta: qué prompt se usó, qué documentos se recuperaron, qué herramientas se llamaron, cuánto costó y dónde se fue el tiempo. La observabilidad es la diferencia entre depurar con evidencia y adivinar.",
            "diagram": ("latency", {"x": "peticiones", "y": "latencia"}),
            "caption": "La media engaña: una minoría de peticiones lentas puede arruinar la experiencia. Mira p50, p95 y p99 por etapa.",
            "sections": [
                {
                    "h": "Trazas y spans",
                    "p": [
                        "Una traza representa una petición completa; los spans representan sus etapas: autenticación, retrieval, reranking, llamada al modelo, herramienta, validación. Cada span tiene inicio, duración, atributos y estado. Con esa estructura puedes ver que el p95 se dispara por el reranking y no por el modelo, o que un proveedor tarda el triple en ciertas horas.",
                        "Registra identificadores, versiones y decisiones, no solo tiempos. La versión del prompt, el modelo, la temperatura, el número de tokens de entrada y salida, los documentos recuperados y la herramienta llamada permiten reproducir el contexto. Evita guardar datos personales innecesarios; si necesitas depurar, anonimiza o muestrea. La observabilidad no justifica almacenar todo para siempre.",
                        "OpenTelemetry ofrece un estándar para trazas, métricas y logs, con convenciones semánticas para aplicaciones de IA. Usarlo te permite integrar con herramientas existentes y no inventar un formato propietario. Para un portfolio, una traza bien instrumentada impresiona más que un dashboard bonito sin datos detrás.",
                    ],
                },
                {
                    "h": "Métricas que importan",
                    "p": [
                        "Para latencia, mide percentiles, no solo media: p50, p95 y p99, y descompón por etapa. Para generación, separa tiempo hasta el primer token (TTFT) y tiempo por token de salida. Para coste, mide tokens de entrada, salida y caché, y calcula coste por tarea completada. Para calidad, mide tasa de errores, reintentos, respuestas vacías, abstención y feedback.",
                        "Define SLOs internos: por ejemplo, el 95 % de las peticiones responde en menos de tres segundos y el 99 % no devuelve error. Un SLO no es una promesa al cliente; es un objetivo que guía prioridades y alertas. El error budget te dice cuánto puedes arriesgar antes de congelar cambios y estabilizar. Sin SLO, cualquier latencia parece aceptable hasta que un cliente se queja.",
                        "Las alertas deben ser accionables. «La latencia subió» no dice qué hacer; «el p99 de retrieval supera 2 s durante cinco minutos» sí. Alerta sobre síntomas que afectan al usuario, no sobre cada métrica. Y revisa las alertas: demasiadas alertas equivalen a ninguna, porque el equipo aprende a ignorarlas.",
                    ],
                },
                {
                    "h": "Feedback y aprendizaje",
                    "p": [
                        "El feedback del usuario es una señal, no una verdad. Un pulgar abajo puede indicar una respuesta incorrecta, un formato incómodo o una expectativa mal gestionada. Clasifica el feedback, correlaciónalo con trazas y revisa muestras. Si lo usas como métrica principal sin contexto, optimizarás la simpatía en lugar de la utilidad.",
                        "Cierra el bucle: un fallo detectado en producción debe generar un caso de evaluación, una corrección y una verificación. Ese ciclo —observar, reproducir, corregir, evaluar, desplegar— es el corazón de un sistema que mejora. Sin él, la observabilidad solo produce dashboards que nadie mira.",
                        "Documenta los incidentes. Un postmortem sin culpa que explique qué pasó, qué se detectó, qué faltó y qué se cambió es un activo del equipo. En una entrevista, contar un incidente real con su traza y su corrección demuestra más madurez que enumerar herramientas de monitorización.",
                    ],
                },
            ],
            "brief": [
                "Traza cada petición con spans por etapa, versión, tokens y fuentes",
                "Mide p50/p95/p99, TTFT, coste por tarea y tasa de errores, no solo la media",
                "Define SLOs y error budgets; alerta sobre síntomas accionables",
                "Convierte feedback e incidentes en casos de evaluación y correcciones verificadas",
            ],
            "keys": [
                "Una media de latencia puede ocultar una cola que arruina la experiencia.",
                "Sin versión de prompt y modelo, una traza no es reproducible.",
                "El coste se mide por tarea completada, no por token aislado.",
                "Las alertas deben decir qué mirar y qué hacer.",
                "Todo incidente debe cerrar con un caso de evaluación nuevo.",
            ],
            "example": "Un asistente parece lento solo por la tarde. El equipo mira la media y no ve nada raro. Al descomponer el p99 por etapa, descubre que el proveedor de embeddings tarda seis veces más en horas punta. Añaden caché de embeddings y un timeout con fallback. El p99 baja y el coste también. La media nunca lo habría mostrado.",
            "caution": "No registres prompts y respuestas completas sin pensar en privacidad y retención. Los logs son una copia de los datos del usuario; aplica minimización, acceso restringido y caducidad.",
            "route": {
                "books": [
                    "LLMOps: capítulos de observabilidad y operación.",
                    "Designing Machine Learning Systems: capítulos de monitorización.",
                    "Evals for AI Engineers: capítulos de producción y feedback.",
                ],
                "all": [
                    "Curso LLMOps, módulos de operación.",
                    "Curso Diseño de Sistemas de ML, módulo de monitorización.",
                    "Curso Evaluación de Sistemas de IA, módulo de producción.",
                ],
                "build": "Una traza con spans por etapa, un dashboard de p50/p95/p99 y coste, y un SLO escrito.",
                "done": "Puedes reconstruir una petición lenta y señalar la etapa responsable con datos.",
            },
            "sources": [
                "Libros: LLMOps (Abi Aryan), Designing Machine Learning Systems (Chip Huyen), Evals for AI Engineers.",
                "Oficial: https://opentelemetry.io/docs/ · https://opentelemetry.io/docs/specs/semconv/gen-ai/",
                "Monitorización: https://sre.google/sre-book/service-level-objectives/",
                "Cursos: LLMOps, Diseño de Sistemas de ML y Evaluación de Sistemas de IA.",
            ],
            "search": "observabilidad trazas spans slo latencia p95 p99 coste tokens feedback",
        },
        {
            "id": "rutaaim6l3",
            "lnum": 3,
            "title": "Seguridad, riesgos y gobernanza",
            "minutes": 13,
            "lead": "Un sistema de IA combina datos, modelos, herramientas y personas; cada uno añade riesgos. La inyección de prompt, la fuga de datos, el exceso de agencia y la cadena de suministro no se resuelven con un filtro. Se gestionan con un mapa de riesgos, controles proporcionados y evidencia de que funcionan. La gobernanza no es burocracia: es lo que permite operar sin sorpresas.",
            "diagram": ("matrix", {"rows": ["Inyección", "Fuga de datos", "Herramientas", "Salida insegura"], "cols": ["Prevención", "Detección", "Respuesta"], "mark": 0}),
            "caption": "Cada riesgo necesita prevención, detección y respuesta. Un control que solo previene no te dice si falló.",
            "sections": [
                {
                    "h": "El mapa de riesgos",
                    "p": [
                        "OWASP LLM Top 10 es un buen punto de partida: inyección de prompt, fuga de información sensible, envenenamiento de datos, denegación de servicio, cadena de suministro, divulgación de información, acciones inseguras, exceso de agencia, dependencia excesiva y robo de modelos. No todos aplican a tu sistema; prioriza según el daño y la probabilidad en tu contexto.",
                        "La inyección de prompt puede ser directa (el usuario escribe instrucciones maliciosas) o indirecta (un documento, una web o un correo contiene instrucciones que el modelo obedece). La defensa no es una frase en el prompt: es separar datos de instrucciones, limitar herramientas, validar salidas y no dar acceso a acciones sensibles sin aprobación. Asume que el contenido externo puede ser hostil.",
                        "La fuga de datos ocurre por prompts, logs, índices o respuestas. Un RAG puede recuperar un documento que el usuario no debería ver si los permisos no se aplican en el retrieval. Un log puede guardar una clave. Un agente puede enviar datos a una herramienta externa. Clasifica la información, aplica acceso por fila o documento y revisa qué sale del perímetro.",
                    ],
                },
                {
                    "h": "Controles y evidencia",
                    "p": [
                        "Un control es una medida concreta: autenticación, autorización, cifrado, aislamiento, rate limiting, validación de esquema, lista de herramientas permitidas, aprobación humana, filtro de salida, registro de auditoría. Cada control debe tener un responsable, una prueba y una evidencia. «Tenemos políticas» no es evidencia; «probamos diez intentos de inyección y bloqueamos nueve, y el décimo se escala» sí lo es.",
                        "La cadena de suministro incluye modelos, librerías, datasets y servidores MCP. Fija versiones, verifica procedencias, revisa licencias y mantén un inventario. Un modelo descargado de un repositorio sin verificar puede incluir código malicioso o pesos alterados. La seguridad de la IA hereda la seguridad del software; no la sustituye.",
                        "La respuesta a incidentes necesita un plan: quién detecta, quién decide, cómo se contiene, cómo se comunica y cómo se aprende. Ten un interruptor para desactivar herramientas o el sistema completo, y ensaya el procedimiento. Un incidente real no es el momento para descubrir que nadie sabe quién tiene la clave.",
                    ],
                },
                {
                    "h": "Gobernanza útil",
                    "p": [
                        "La gobernanza define roles, decisiones y evidencias. ¿Quién aprueba un nuevo caso de uso? ¿Quién revisa los datos? ¿Quién puede cambiar el modelo? ¿Dónde se documentan las limitaciones? Un marco como NIST AI RMF propone funciones de gobernar, mapear, medir y gestionar; úsalo como checklist, no como paper decorativo.",
                        "La regulación avanza: la UE AI Act clasifica sistemas por riesgo y exige transparencia, evaluación y supervisión en los casos de alto riesgo. No necesitas ser abogado, pero sí saber si tu sistema toma decisiones sobre personas, salud, empleo o crédito, y qué obligaciones podría tener. Documenta el propósito, los límites y las métricas; eso ayuda tanto a cumplir como a diseñar mejor.",
                        "La gobernanza madura es proporcional. Un prototipo interno no necesita el mismo aparato que un sistema que decide créditos. Aplica controles según el riesgo, revisa periódicamente y mantén un registro de decisiones. El objetivo no es impedir la innovación, sino evitar que un fallo previsible destruya la confianza y el producto.",
                    ],
                },
            ],
            "brief": [
                "Prioriza riesgos con OWASP LLM Top 10 según daño y probabilidad en tu contexto",
                "La inyección indirecta viene de documentos y webs; separa datos de instrucciones y limita herramientas",
                "Cada control necesita prueba y evidencia, no solo una política escrita",
                "Gobernanza proporcional: roles, decisiones, documentación y respuesta a incidentes",
            ],
            "keys": [
                "Asume que todo contenido externo puede contener instrucciones hostiles.",
                "Los permisos del retrieval son parte de la seguridad, no del prompt.",
                "Un control sin prueba es una intención, no una garantía.",
                "La cadena de suministro incluye modelos, datasets y servidores MCP.",
                "Aplica controles proporcionales al riesgo y revisa su eficacia.",
            ],
            "example": "Un RAG interno responde con documentos de otra división porque el índice no filtra por permisos. El equipo añade control de acceso a nivel de documento, pruebas con dos usuarios de divisiones distintas y un registro de qué documentos se recuperaron. La respuesta correcta no era «mejorar el prompt», sino aplicar autorización en la capa de datos.",
            "caution": "No trates la seguridad como una fase final. Si añades permisos y auditoría después de construir el agente, tendrás que rehacer la arquitectura. Diseña el acceso y el registro desde el primer prototipo.",
            "route": {
                "books": [
                    "LLMOps: capítulos de seguridad y gobierno.",
                    "Evals for AI Engineers: capítulos de evaluación de riesgos.",
                    "Building Applications with AI Agents: capítulos de control y seguridad.",
                ],
                "all": [
                    "Curso LLMOps, módulo de seguridad.",
                    "Curso Evaluación de Sistemas de IA, módulo de seguridad.",
                    "Curso Agentes de IA, módulo de control.",
                ],
                "build": "Un registro de riesgos con cinco entradas, controles, pruebas y evidencia; más un intento de inyección bloqueado.",
                "done": "Puedes explicar un riesgo, su control, cómo lo probaste y qué harías si falla.",
            },
            "sources": [
                "Libros: LLMOps, Evals for AI Engineers, Building Applications with AI Agents.",
                "Oficial: https://owasp.org/www-project-top-10-for-large-language-model-applications/ · https://www.nist.gov/itl/ai-risk-management-framework",
                "Regulación: https://artificialintelligenceact.eu/ y el texto oficial en EUR-Lex.",
                "Cursos: LLMOps, Evaluación de Sistemas de IA y Agentes de IA.",
            ],
            "search": "seguridad gobernanza owasp prompt injection fuga datos permisos cadena suministro nist ai act",
        },
    ],
    "quiz": {
        "id": "rutaaim6q",
        "title": "Cierre del módulo 06",
        "summary": [
            "Las evals convierten calidad en pruebas reproducibles y crecen con los fallos reales.",
            "La observabilidad reconstruye una petición con trazas, versiones, tokens y coste.",
            "Los SLO y percentiles permiten priorizar latencia y fiabilidad con datos.",
            "La seguridad se gestiona con riesgos priorizados, controles probados y gobernanza proporcional.",
        ],
        "questions": [
            {
                "q": "¿Qué hace útil a un conjunto de evaluación?",
                "options": [
                    "Tener miles de casos generados sin revisar",
                    "Ser representativo del uso real e incluir casos difíciles, ambiguos y sin respuesta",
                    "Usar solo preguntas fáciles para subir la métrica",
                    "Cambiar en cada ejecución",
                ],
                "answer": 1,
                "why": "La representatividad y la dificultad realista detectan fallos que un conjunto fácil oculta.",
            },
            {
                "q": "¿Por qué se miran p95 y p99 además de la media?",
                "options": [
                    "Porque la media siempre es falsa",
                    "Porque una minoría de peticiones lentas puede arruinar la experiencia y la media la diluye",
                    "Porque los percentiles son más baratos",
                    "Porque el proveedor los exige",
                ],
                "answer": 1,
                "why": "La cola de latencia refleja a los usuarios que sufren; la media esconde esos casos.",
            },
            {
                "q": "¿Qué es una inyección de prompt indirecta?",
                "options": [
                    "Un usuario escribe un insulto",
                    "Instrucciones maliciosas ocultas en documentos, webs o correos que el modelo procesa",
                    "Un error del tokenizador",
                    "Una actualización del proveedor",
                ],
                "answer": 1,
                "why": "El contenido externo puede contener instrucciones que el modelo confunde con órdenes legítimas.",
            },
            {
                "q": "¿Qué significa gobernanza proporcionada al riesgo?",
                "options": [
                    "Aplicar el mismo control a todos los sistemas",
                    "Aplicar controles y evidencia según el daño potencial y el contexto",
                    "No documentar nada para innovar",
                    "Delegar toda la responsabilidad al proveedor del modelo",
                ],
                "answer": 1,
                "why": "Un prototipo interno y un sistema que decide créditos no requieren el mismo nivel de control.",
            },
        ],
        "exercises": [
            "Crea un conjunto de veinte casos con categorías y ejecuta dos versiones de tu sistema.",
            "Instrumenta una petición con spans y calcula p50, p95 y coste por tarea.",
            "Escribe un registro de cinco riesgos con control, prueba y evidencia para cada uno.",
        ],
        "search": "evals observabilidad slo seguridad gobernanza prompt injection riesgos",
    },
}
