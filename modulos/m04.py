MODULE = {
    "num": "04",
    "title": "RAG y contexto",
    "sub": "Recuperar la evidencia correcta y demostrar que la usaste",
    "lessons": [
        {
            "id": "rutaaim4l1",
            "lnum": 1,
            "title": "El pipeline de RAG, de la fuente al chunk",
            "minutes": 13,
            "lead": "RAG no es «pegar documentos en un prompt». Es un pipeline con etapas que pueden fallar por separado: extracción, limpieza, chunking, embeddings, indexación y recuperación. La mayoría de los sistemas RAG que responden mal no tienen un problema de modelo, sino de datos y de recuperación. Esta lección construye el pipeline desde la fuente hasta el índice.",
            "diagram": ("stack", ["Fuentes", "Chunking", "Embeddings", "Índice", "Respuesta"]),
            "caption": "Cada capa transforma el dato y añade una oportunidad de pérdida. Si el chunk no contiene la respuesta, el modelo no puede citarla.",
            "sections": [
                {
                    "h": "Extracción y limpieza",
                    "p": [
                        "El primer paso es convertir tus fuentes en texto utilizable. Un PDF puede ser texto seleccionable, una imagen escaneada o una mezcla. Un HTML puede tener navegación, anuncios y contenido duplicado. Una base de datos puede tener campos vacíos y versiones contradictorias. Si no inspeccionas la extracción, indexarás basura con buenos embeddings: el modelo recuperará basura con mucha seguridad.",
                        "Documenta el origen de cada fragmento: ruta, título, sección, fecha, versión, idioma y permisos. Esos metadatos permiten filtrar por vigencia, respetar el acceso y citar la fuente. Sin ellos, un RAG corporativo no puede distinguir una política derogada de la vigente ni impedir que un usuario vea un documento de otro departamento. La trazabilidad empieza antes del embedding.",
                        "La limpieza no es cosmética. Elimina encabezados repetidos, pies de página, marcas de agua y texto de navegación; conserva títulos, listas y tablas relevantes. Normaliza fechas y unidades cuando puedas. Si el documento tiene estructura, aprovecha los encabezados para crear chunks coherentes en lugar de cortar por número de caracteres. Un chunk que empieza a mitad de una frase pierde el sujeto y el sentido.",
                    ],
                },
                {
                    "h": "Chunking con intención",
                    "p": [
                        "Un chunk es la unidad que recuperas y envías al modelo. Su tamaño es un compromiso: trozos pequeños mejoran la precisión de la búsqueda pero pierden contexto; trozos grandes conservan contexto pero diluyen la señal y gastan tokens. No hay un tamaño universal. Empieza por unidades semánticas (párrafo, sección, fila de tabla) y añade solapamiento solo si las ideas cruzan fronteras.",
                        "El solapamiento ayuda a no cortar una idea, pero duplica contenido y puede hacer que el retrieval devuelva tres versiones del mismo pasaje. Si usas solapamiento, mide el efecto en recall y en coste. Para documentos con estructura, prueba chunking por encabezados y guarda el título de la sección como metadato; a menudo mejora más que ajustar el tamaño en caracteres.",
                        "El chunking ideal depende de las preguntas. Si el usuario pregunta por una cifra concreta, necesitas chunks pequeños y precisos. Si pregunta por el procedimiento completo, necesitas secciones más grandes o la capacidad de recuperar varios chunks y ordenarlos. Diseña el chunking a partir de un conjunto de preguntas reales, no de una intuición sobre lo que «debería» funcionar.",
                    ],
                },
                {
                    "h": "Embeddings, índice y actualización",
                    "p": [
                        "Un embedding convierte texto en un vector que representa su significado de forma aproximada. Dos textos con ideas parecidas quedan cerca en ese espacio, aunque no compartan palabras. Esa es su fuerza y su límite: la similitud semántica no equivale a relevancia para la tarea. «Cancelar suscripción» y «dar de baja el plan» pueden ser vecinos, pero también puede serlo una frase que habla de cancelar un vuelo.",
                        "El índice almacena esos vectores y permite buscar los más cercanos. pgvector añade búsqueda vectorial a PostgreSQL y te deja combinar filtros relacionales con similitud; una base vectorial especializada ofrece escala y funciones adicionales. Para un portfolio, pgvector suele ser suficiente y demuestra que sabes usar la base de datos que ya tienes. Elige por patrón de acceso y operación, no por marketing.",
                        "El índice envejece. Los documentos cambian, se borran y se añaden. Necesitas un proceso de reindexación, una forma de marcar versiones obsoletas y una prueba que detecte documentos sin indexar. Si un usuario pregunta por la política de 2026 y tu índice solo llega a 2024, el fallo es de actualización. Diseña la frescura como un requisito, no como una tarea pendiente.",
                    ],
                },
            ],
            "brief": [
                "Extraer, limpiar y enriquecer con metadatos antes de pensar en embeddings",
                "El chunking es un compromiso entre precisión, contexto y coste; desígnalo con preguntas reales",
                "El embedding mide similitud semántica, no relevancia garantizada para tu tarea",
                "El índice necesita reindexación, versiones y una prueba de frescura",
            ],
            "keys": [
                "Si el texto extraído es basura, el RAG recuperará basura con seguridad.",
                "Guarda fuente, sección, fecha, versión y permisos en cada chunk.",
                "Prefiere unidades semánticas antes que cortes ciegos por caracteres.",
                "Mide el chunking contra preguntas reales, no contra intuiciones.",
                "Un índice sin proceso de actualización es una fotografía caducada.",
            ],
            "example": "Una consultora indexa 2 000 páginas de normativa. Las respuestas citan artículos derogados. Al revisar, descubre que el pipeline extrae el PDF completo y corta cada 500 caracteres, sin guardar la fecha ni el título. Rehacen la ingesta por secciones, añaden vigencia y filtran por fecha. El recall no cambia mucho, pero la tasa de respuestas correctas se dispara porque ahora recuperan el artículo vigente.",
            "caution": "No midas el éxito de RAG por la fluidez de la respuesta. Una respuesta bien escrita sobre el documento equivocado es peor que un «no encuentro esa información», porque genera confianza falsa. Mide retrieval y fidelidad por separado.",
            "route": {
                "books": [
                    "AI Engineering: capítulo 6, RAG y recuperación.",
                    "Hands-On Large Language Models: capítulo de búsqueda semántica.",
                    "LLM Engineer's Handbook: capítulos de ingesta y pipeline.",
                ],
                "all": [
                    "Curso AI Engineering, módulo de RAG.",
                    "Curso LLM en la práctica, módulo de recuperación.",
                    "Curso LLM Engineer, módulo de datos.",
                ],
                "build": "Un pipeline que ingiera diez documentos, cree chunks con metadatos y los indexe en pgvector.",
                "done": "Puedes mostrar un chunk con su fuente, fecha y sección, y explicar por qué elegiste ese tamaño.",
            },
            "sources": [
                "Libros: AI Engineering (Chip Huyen), Hands-On Large Language Models, LLM Engineer's Handbook.",
                "Oficial: https://github.com/pgvector/pgvector · https://www.postgresql.org/docs/",
                "Embeddings: https://platform.openai.com/docs/guides/embeddings · https://huggingface.co/docs/transformers/",
                "Cursos: AI Engineering, LLM en la práctica y LLM Engineer.",
            ],
            "search": "rag pipeline ingesta chunking embeddings pgvector índice metadatos reindexación",
        },
        {
            "id": "rutaaim4l2",
            "lnum": 2,
            "title": "Retrieval híbrido, filtros y reranking",
            "minutes": 12,
            "lead": "Recuperar bien es más difícil que generar bien. La búsqueda vectorial encuentra paráfrasis, pero pierde códigos y nombres exactos; la búsqueda léxica encuentra términos exactos, pero no entiende sinónimos. Los sistemas maduros combinan ambas, filtran por metadatos y reordenan los candidatos antes de enviarlos al modelo.",
            "diagram": ("bars", [("Vectorial", 0.62), ("BM25", 0.55), ("Híbrido", 0.81)]),
            "caption": "Ilustración de un patrón habitual: la combinación de señales suele superar a cada estrategia por separado, siempre que se mida en tu corpus.",
            "sections": [
                {
                    "h": "Denso, léxico e híbrido",
                    "p": [
                        "La búsqueda densa usa embeddings y mide similitud en un espacio vectorial. Es buena para preguntas conceptuales y paráfrasis: «¿cómo doy de baja mi cuenta?» puede encontrar «procedimiento de cancelación» aunque no comparta palabras. Su punto débil son los identificadores, códigos de producto, nombres propios y términos raros que el tokenizador fragmenta o que no aparecen en el entrenamiento.",
                        "La búsqueda léxica, como BM25, puntúa por coincidencia de términos y frecuencia, con normalización por longitud. Es excelente para códigos, siglas y nombres exactos, y sigue siendo una línea base muy difícil de superar en dominios técnicos. Su punto débil es la sinonimia y la paráfrasis. Si tu corpus tiene referencias como «ISO 27001» o «ERR-4021», necesitas señal léxica.",
                        "La búsqueda híbrida combina ambas puntuaciones. Una forma sencilla es Reciprocal Rank Fusion: cada lista aporta 1/(k + posición) y se suman. No necesitas calibrar escalas dispares. Después puedes aplicar filtros por metadatos (fecha, departamento, idioma, permisos) y limitar a los mejores candidatos. El resultado es una lista más robusta que cualquiera de las dos por separado.",
                    ],
                },
                {
                    "h": "Filtros y consultas",
                    "p": [
                        "Los filtros son tan importantes como la similitud. Un usuario del departamento de ventas no debe recuperar documentos de recursos humanos; una pregunta sobre 2026 no debe citar la política de 2023. Aplica los filtros antes o durante la búsqueda, no después de generar, y verifica que el índice tenga los campos necesarios. Un filtro mal diseñado puede dejar el recall a cero.",
                        "Las preguntas reales no siempre se parecen a los documentos. Un usuario pregunta «¿cuánto tardo en cobrar?» y el documento dice «plazo de liquidación». La reescritura de consultas —expandir sinónimos, generar varias formulaciones, extraer entidades— puede mejorar el recall, pero añade latencia y riesgo de desviación. Mide cada técnica; no la añadas por defecto.",
                        "El número de candidatos (`k`) también es una decisión. Recuperar tres chunks puede bastar para una pregunta factual; recuperar veinte y reordenar puede mejorar la cobertura en preguntas complejas, a costa de tokens y latencia. Empieza con un valor, mide recall@k y ajusta. No hay un `k` mágico, hay un presupuesto y una tarea.",
                    ],
                },
                {
                    "h": "Reranking y evaluación del retrieval",
                    "p": [
                        "El reranking toma los candidatos recuperados y los reordena con un modelo más costoso, normalmente un cross-encoder que lee consulta y documento juntos. Es más preciso que la similitud vectorial porque modela la interacción entre ambos, pero también más lento. Úsalo sobre una lista corta (20–50 candidatos), no sobre todo el corpus, y mide la ganancia frente al coste.",
                        "La métrica central del retrieval es recall@k: en qué proporción de casos la evidencia correcta aparece entre los primeros k resultados. Si la evidencia no está, el modelo no puede responder bien. Añade precision@k si el contexto es limitado y MRR si te importa la posición del primer acierto. Construye un conjunto de preguntas con la fuente correcta etiquetada; sin etiquetas, no hay evaluación.",
                        "Analiza los fallos por tipo: no se recuperó, se recuperó tarde, se recuperó el documento equivocado, se recuperó la versión antigua, el filtro excluyó lo correcto. Cada causa tiene una solución distinta. Esta tabla de fallos es más valiosa que un promedio global y es exactamente lo que un entrevistador quiere ver cuando pregunta cómo mejoraste un RAG.",
                    ],
                },
            ],
            "brief": [
                "Denso entiende paráfrasis; léxico encuentra códigos y nombres exactos; híbrido combina ambos",
                "Los filtros por metadatos aplican vigencia, permisos e idioma antes de generar",
                "El reranking mejora la precisión sobre una lista corta, con coste de latencia",
                "Recall@k y una tabla de fallos por tipo son la base para mejorar retrieval",
            ],
            "keys": [
                "Si tu corpus tiene códigos, necesitas señal léxica además de embeddings.",
                "Filtra por vigencia y permisos; no confíes en que el modelo ignore lo que no debe ver.",
                "Mide recall@k con evidencia etiquetada antes de cambiar el modelo.",
                "Reordena pocos candidatos; rerankear todo el corpus no escala.",
                "Clasifica los fallos: no recuperado, tarde, equivocado o versión antigua.",
            ],
            "example": "Un buscador interno falla con preguntas sobre el código de error «E-1042». La búsqueda vectorial devuelve documentación genérica porque el código se fragmenta en tokens. El equipo añade BM25 y fusión de rankings; el recall@5 de esas preguntas pasa del 30 % al 85 %. No cambian el modelo ni el prompt: cambian la recuperación.",
            "caution": "No compares métricas de retrieval con conjuntos de evaluación distintos. Si cambias las preguntas, el chunking y el modelo a la vez, no sabrás qué causó la mejora. Cambia una variable por experimento.",
            "route": {
                "books": [
                    "AI Engineering: capítulo 6, recuperación y evaluación.",
                    "Hands-On Large Language Models: búsqueda semántica y reranking.",
                    "Evals for AI Engineers: métricas de recuperación.",
                ],
                "all": [
                    "Curso AI Engineering, módulo de RAG.",
                    "Curso Evaluación de Sistemas de IA, módulo de retrieval.",
                    "Curso LLM en la práctica, módulo de búsqueda.",
                ],
                "build": "Un comparador de búsqueda vectorial, BM25 e híbrida con recall@5 sobre veinte preguntas etiquetadas.",
                "done": "Puedes mostrar qué estrategia gana en tu corpus y cuánto cuesta en latencia.",
            },
            "sources": [
                "Libros: AI Engineering, Hands-On Large Language Models, Evals for AI Engineers.",
                "Oficial: https://www.elastic.co/guide/en/elasticsearch/reference/current/knn-search.html · https://github.com/pgvector/pgvector",
                "BM25: https://www.elastic.co/guide/en/elasticsearch/reference/current/index-modules-similarity.html",
                "Cursos: AI Engineering, Evaluación de Sistemas de IA y LLM en la práctica.",
            ],
            "search": "retrieval híbrido bm25 vectorial reranking recall filtros metadatos rrf",
        },
        {
            "id": "rutaaim4l3",
            "lnum": 3,
            "title": "Context engineering y evaluación de RAG",
            "minutes": 13,
            "lead": "Recuperar es la mitad del trabajo; la otra mitad es decidir qué entra en el contexto, en qué orden, con qué formato y con qué límites. El context engineering es la disciplina de presupuestar tokens y maximizar la evidencia útil. Y como todo cambio en RAG puede mejorar una métrica y empeorar otra, necesitas evaluar retrieval y respuesta por separado.",
            "diagram": ("flow", ["Pregunta", "Retrieval", "Selección", "Compresión", "Respuesta", "Cita"]),
            "caption": "El contexto se construye: se recupera, se selecciona, se ordena, se comprime y se cita. Cada paso debe tener un criterio y una métrica.",
            "sections": [
                {
                    "h": "Presupuesto y orden del contexto",
                    "p": [
                        "El contexto es un presupuesto finito. Reserva tokens para la instrucción, el historial, la evidencia, el formato de salida y la respuesta. Si metes diez documentos, el modelo puede perder el hilo o ignorar los del medio. Empieza por los tres a cinco chunks más relevantes, ordena la evidencia por importancia y coloca las instrucciones críticas al principio y al final, donde el modelo atiende mejor.",
                        "La compresión ayuda cuando los chunks son largos. Puedes extraer solo las frases relevantes, resumir con un modelo pequeño o usar ventanas alrededor de la coincidencia. Comprimir reduce coste y ruido, pero puede eliminar matices y aumentar la latencia. Mide fidelidad antes y después; una compresión agresiva que borra la condición legal de una respuesta es un fallo grave.",
                        "El formato también importa. Etiqueta cada fragmento con su fuente y fecha, separa claramente los documentos de las instrucciones y pide al modelo que cite el identificador. Un contexto bien etiquetado facilita la cita, la verificación y la depuración. Un bloque de texto continuo sin marcas convierte la atribución en una lotería.",
                    ],
                },
                {
                    "h": "Qué medir en un RAG",
                    "p": [
                        "Evalúa en dos capas. Primero retrieval: ¿aparece la evidencia correcta en los primeros k? ¿Es la versión vigente? ¿Se respetan los filtros? Después respuesta: ¿es fiel a la evidencia? ¿Responde la pregunta? ¿Cita correctamente? ¿Se niega cuando no hay información? Un sistema puede tener buen retrieval y mala respuesta por un prompt confuso, o buena redacción y retrieval pésimo.",
                        "La fidelidad (faithfulness) mide si las afirmaciones de la respuesta están respaldadas por el contexto. La relevancia de la respuesta mide si contesta lo que se preguntó. La corrección exige una referencia humana o un juez calibrado. No mezcles estas métricas en un único número sin entender qué estás optimizando; un promedio alto puede ocultar fallos sistemáticos en un tipo de pregunta.",
                        "Los jueces automáticos aportan escala, pero necesitan calibración. Compara sus puntuaciones con un conjunto evaluado por personas, mide el acuerdo y revisa los casos límite. Un juez con sesgo hacia respuestas largas o hacia su propio modelo puede darte una falsa sensación de calidad. Úsalo para filtrar y priorizar revisión, no para certificar verdad.",
                    ],
                },
                {
                    "h": "Ablaciones y mejora continua",
                    "p": [
                        "Una ablación cambia una pieza y mide el efecto. Quita el reranking, cambia el tamaño de chunk, varía k, sustituye el modelo, elimina las citas. Así descubres qué aporta cada componente. Es la forma más honesta de mejorar un RAG y la que produce historias concretas para entrevistas: «probé tres configuraciones, esta subió el recall y esta otra bajó la latencia».",
                        "Mantén un conjunto de evaluación con preguntas fáciles, difíciles, ambiguas, sin respuesta y adversarias. Actualízalo cuando aparezcan fallos reales. Ejecútalo en cada cambio relevante y guarda los resultados con la versión del pipeline. Sin esta disciplina, cada mejora es una impresión y cada regresión se descubre en producción.",
                        "El objetivo final no es un RAG perfecto, sino un sistema que sabe cuándo no sabe. Permitir «no encuentro evidencia suficiente» y mostrar las fuentes es una característica, no una debilidad. Un asistente que reconoce sus límites genera más confianza que uno que siempre responde con seguridad. Esa es la diferencia entre una demo y una herramienta que alguien usaría en su trabajo.",
                    ],
                },
            ],
            "brief": [
                "Presupuesta tokens y ordena la evidencia; el medio del contexto se pierde",
                "Etiqueta cada fragmento con fuente y fecha para permitir citas y verificación",
                "Mide retrieval y respuesta por separado: recall, fidelidad, relevancia y citas",
                "Haz ablaciones y mantén un conjunto de casos que crezca con los fallos reales",
            ],
            "keys": [
                "El contexto se diseña: selecciona, ordena, comprime y cita.",
                "No metas documentos solo por si acaso; el ruido compite con la evidencia.",
                "Un juez automático se calibra contra personas antes de confiar en él.",
                "Cada cambio de RAG se prueba con el mismo conjunto y una variable a la vez.",
                "Saber decir «no hay evidencia» es una funcionalidad, no un fallo.",
            ],
            "example": "Un asistente legal responde con seguridad a preguntas sin base documental. El equipo añade un umbral de similitud, una instrucción de abstención y una métrica de respuestas sin evidencia. La cobertura baja un 8 %, pero la tasa de respuestas incorrectas cae a la mitad. Los usuarios confían más y consultan menos al equipo de soporte. La abstención fue la mejora.",
            "caution": "No uses el mismo modelo como juez y como generador sin revisar el sesgo. Un modelo tiende a preferir respuestas que se parecen a las suyas. Si puedes, usa un juez distinto, rúbricas explícitas y una muestra revisada por humanos.",
            "route": {
                "books": [
                    "AI Engineering: capítulo 6 y capítulo de evaluación.",
                    "Evals for AI Engineers: capítulos de métricas y jueces.",
                    "LLM Engineer's Handbook: capítulos de evaluación de RAG.",
                ],
                "all": [
                    "Curso Evaluación de Sistemas de IA, módulos 1–2.",
                    "Curso AI Engineering, módulo de RAG y evaluación.",
                    "Curso LLM Engineer, módulo de evaluación.",
                ],
                "build": "Un informe de evaluación con recall@5, fidelidad, relevancia, citas y una tabla de fallos por tipo.",
                "done": "Puedes comparar dos configuraciones de RAG con métricas y explicar qué cambió y a qué coste.",
            },
            "sources": [
                "Libros: AI Engineering, Evals for AI Engineers (Shankar y Husain), LLM Engineer's Handbook.",
                "Oficial: https://docs.ragas.io/ · https://github.com/openai/evals",
                "Contexto: https://platform.openai.com/docs/guides/text-generation",
                "Cursos: Evaluación de Sistemas de IA, AI Engineering y LLM Engineer.",
            ],
            "search": "context engineering presupuesto contexto fidelidad relevancia recall citas ablación jueces",
        },
    ],
    "quiz": {
        "id": "rutaaim4q",
        "title": "Cierre del módulo 04",
        "summary": [
            "RAG es un pipeline de datos: extracción, chunking, embeddings, índice y recuperación.",
            "La búsqueda híbrida, los filtros por metadatos y el reranking mejoran el recall y la precisión.",
            "El context engineering selecciona, ordena, comprime y cita la evidencia dentro de un presupuesto.",
            "Se evalúa en dos capas: retrieval y respuesta, con métricas separadas y casos etiquetados.",
        ],
        "questions": [
            {
                "q": "¿Cuál es la causa más frecuente de un RAG que responde mal?",
                "options": [
                    "El modelo tiene pocos parámetros",
                    "La evidencia correcta no se recupera o el texto se indexó mal",
                    "El usuario escribe con faltas de ortografía",
                    "La interfaz no usa modo oscuro",
                ],
                "answer": 1,
                "why": "Si el chunk correcto no está en el contexto, el modelo no puede responder con fidelidad; el problema está en datos o retrieval.",
            },
            {
                "q": "¿Qué aporta la búsqueda híbrida frente a la vectorial sola?",
                "options": [
                    "Elimina la necesidad de evaluar",
                    "Combina similitud semántica con coincidencia exacta de términos y códigos",
                    "Reduce el corpus automáticamente",
                    "Garantiza respuestas verdaderas",
                ],
                "answer": 1,
                "why": "La señal léxica cubre identificadores y nombres que los embeddings pueden diluir; la fusión de rankings suele ser más robusta.",
            },
            {
                "q": "¿Qué mide recall@k?",
                "options": [
                    "La velocidad de la respuesta",
                    "La proporción de casos en que la evidencia correcta aparece entre los primeros k resultados",
                    "El número de tokens generados",
                    "La satisfacción del usuario",
                ],
                "answer": 1,
                "why": "Recall@k evalúa la cobertura del retrieval antes de que el modelo genere nada.",
            },
            {
                "q": "¿Por qué conviene permitir que el sistema diga «no hay evidencia»?",
                "options": [
                    "Porque reduce el coste de los embeddings",
                    "Porque evita respuestas seguras sobre información que no está respaldada",
                    "Porque mejora el ranking de Google",
                    "Porque elimina la necesidad de citas",
                ],
                "answer": 1,
                "why": "La abstención reduce alucinaciones y aumenta la confianza; es preferible a inventar una respuesta plausible.",
            },
        ],
        "exercises": [
            "Indexa diez documentos con metadatos y muestra tres chunks con su fuente y fecha.",
            "Compara búsqueda vectorial, BM25 e híbrida con veinte preguntas y calcula recall@5.",
            "Escribe un informe de evaluación con fidelidad, relevancia, citas y una tabla de fallos por tipo.",
        ],
        "search": "rag chunking retrieval híbrido recall contexto fidelidad citas evaluación",
    },
}
