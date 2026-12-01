MODULE = {
    "num": "02",
    "title": "Base de ingeniería",
    "sub": "Python, APIs, SQL, Git y contenedores sin excusas",
    "lessons": [
        {
            "id": "rutaaim2l1",
            "lnum": 1,
            "title": "Python y APIs que aguantan",
            "minutes": 12,
            "lead": "Cuando una oferta pide Python, no pide notebooks: pide código que otra persona pueda instalar, probar, desplegar y depurar. Cuando pide APIs, no pide un endpoint que devuelva texto: pide un contrato con validación, errores, tiempos de espera y documentación. Esta lección construye esa base, que es la que sostiene todo lo demás.",
            "diagram": ("flow", ["Request", "Validación", "Lógica", "LLM", "Respuesta"]),
            "caption": "Una API de IA es una cadena de contratos: lo que entra, lo que se valida, lo que se llama y lo que sale.",
            "sections": [
                {
                    "h": "Python de producción",
                    "p": [
                        "El Python que se evalúa en una entrevista tiene menos magia de la que parece: funciones pequeñas, tipos claros, manejo de errores explícito y dependencias declaradas. Usa anotaciones de tipo, modelos de datos y entornos virtuales. Evita el código de notebook con variables globales y celdas ocultas. Si tu proyecto no se puede instalar con un comando y ejecutar con otro, todavía no es un proyecto.",
                        "Aprende lo justo de asincronía para no bloquear una API cuando llamas a un modelo. Una llamada a un proveedor externo tarda cientos de milisegundos o segundos; si tu servidor la ejecuta de forma síncrona en un solo hilo, la cola crece. `async`/`await` ayuda, pero no es una varita: también necesitas timeouts, límites de concurrencia y reintentos con backoff. La documentación oficial de Python y FastAPI cubre lo esencial sin atajos.",
                        "La calidad no se demuestra con un archivo enorme, sino con pruebas. Escribe tests para la lógica pura, para la validación de entrada y para los errores del proveedor. Simula el modelo con un fake para que los tests sean rápidos y deterministas. Un test que llama al modelo real es una prueba de integración, no una prueba unitaria; etiquétalo y ejecútalo aparte.",
                    ],
                },
                {
                    "h": "El contrato de la API",
                    "p": [
                        "Diseña la API antes de escribir la lógica. ¿Qué recibe? ¿Qué devuelve? ¿Qué pasa si el texto es demasiado largo, si falta un campo o si el modelo no responde? Un contrato claro incluye un esquema de entrada, un esquema de salida, códigos de error y límites. FastAPI y Pydantic te permiten declarar ese contrato y generar documentación OpenAPI automáticamente.",
                        "Para una aplicación de IA, el endpoint mínimo tiene tres rutas: salud, generación y métricas. La ruta de salud no debe llamar al modelo; sirve para saber si el proceso está vivo. La de generación debe aceptar un identificador de usuario o sesión, validar el tamaño de entrada y devolver la respuesta con su traza. La de métricas expone latencia, errores y coste, aunque sea en un formato simple al principio.",
                        "El streaming cambia la experiencia y la arquitectura. Si el usuario ve la primera palabra en un segundo, percibe rapidez aunque la respuesta tarde diez. Pero el streaming complica el manejo de errores: ya enviaste parte de la respuesta cuando falla el proveedor. Decide qué hacer en ese caso, documenta el comportamiento y prueba la ruta de fallo. Un sistema que solo funciona en el camino feliz no está listo para producción.",
                    ],
                },
                {
                    "h": "Lo que se evalúa en la práctica",
                    "p": [
                        "En una revisión de código se mira si el servicio es comprensible, si los errores están manejados, si las dependencias están fijadas y si hay tests. En una entrevista se pregunta por qué elegiste FastAPI, cómo validas la salida del modelo, qué pasa si el proveedor tarda y cómo despliegas. No hace falta un framework exótico; hace falta criterio y evidencia.",
                        "Construye una API pequeña que reciba un texto, llame a un modelo con un prompt versionado y devuelva una respuesta validada. Añade un test que simule un timeout y otro que simule una respuesta inválida. Añade un Dockerfile y un README con ejemplos de `curl`. Ese proyecto, aunque sea modesto, demuestra más que diez notebooks.",
                        "La base de ingeniería no es un requisito previo que se resuelve una vez y se olvida. Cada proyecto la vuelve a poner a prueba: el RAG necesita una API, el agente necesita herramientas tipadas, las evals necesitan un runner. Invertir aquí reduce el dolor de todos los módulos siguientes.",
                    ],
                },
            ],
            "brief": [
                "Python de producción: tipos, entornos, errores y tests, no celdas de notebook",
                "La API es un contrato: entrada, salida, errores, límites y documentación",
                "Salud, generación y métricas son el mínimo de un servicio de IA",
                "Streaming mejora la percepción, pero exige diseñar el fallo a mitad de respuesta",
            ],
            "keys": [
                "Si no se instala y se ejecuta con dos comandos, no es un proyecto.",
                "Valida la entrada y la salida con esquemas; no confíes en el modelo.",
                "Simula el modelo en tests unitarios y reserva el real para integración.",
                "Diseña timeouts, reintentos y límites de concurrencia desde el primer endpoint.",
                "Incluye una ruta de salud y una de métricas antes de añadir complejidad.",
            ],
            "example": "Un estudiante construye un endpoint que recibe un correo y devuelve un resumen. En la demo funciona. En la revisión, el entrevistador pregunta qué pasa si el correo tiene 50 000 caracteres. El endpoint no valida y el proveedor devuelve un error 400 que se convierte en un 500. El estudiante añade un límite, un mensaje claro y un test. La historia del fallo se convierte en una de sus mejores respuestas de entrevista.",
            "caution": "No confundas asincronía con paralelismo infinito. Si lanzas cien llamadas al modelo a la vez, el proveedor te limitará y la latencia se disparará. Usa semáforos, colas y presupuestos de concurrencia.",
            "route": {
                "books": [
                    "The Software Engineer's Guidebook: capítulos de código y carrera.",
                    "System Design Interview: diseño de APIs y estimaciones.",
                    "Fundamentals of Software Architecture: características y trade-offs.",
                ],
                "all": [
                    "Curso Software Engineer, módulos de ingeniería.",
                    "Curso System Design, módulos 1–2.",
                    "Curso Fundamentos de Arquitectura, módulos 1–2.",
                ],
                "build": "Una API FastAPI con /health, /generate y /metrics, tests con fake del modelo y Dockerfile.",
                "done": "`pytest` pasa, OpenAPI se genera, el timeout está probado y el README explica cómo ejecutarla.",
            },
            "sources": [
                "Libros: The Software Engineer's Guidebook (Gergely Orosz), System Design Interview (Alex Xu), Fundamentals of Software Architecture (Richards y Ford).",
                "Oficial: https://docs.python.org/3/ · https://fastapi.tiangolo.com/ · https://docs.pydantic.dev/",
                "Pruebas: https://docs.pytest.org/ · https://developer.mozilla.org/es/docs/Web/HTTP",
                "Cursos: Software Engineer, System Design y Fundamentos de Arquitectura.",
            ],
            "search": "python fastapi api pydantic tests pytest async timeout streaming validación",
        },
        {
            "id": "rutaaim2l2",
            "lnum": 2,
            "title": "SQL y datos sin miedo",
            "minutes": 12,
            "lead": "RAG y evals son problemas de datos disfrazados de problemas de modelos. Si no puedes consultar, unir y validar datos, no puedes depurar por qué el retrieval trae el documento equivocado ni por qué una métrica sube o baja. SQL no es un lenguaje de analistas: es una herramienta básica del AI engineer.",
            "diagram": ("stack", ["Fuentes", "Ingesta", "Almacén", "Transformación", "Consumo"]),
            "caption": "El pipeline de datos alimenta el índice, las evals y los dashboards. Si la base está sucia, el modelo solo amplifica el ruido.",
            "sections": [
                {
                    "h": "El modelo relacional",
                    "p": [
                        "Una base relacional organiza la información en tablas con filas y columnas, y usa claves para relacionarlas. Un `JOIN` combina tablas; un índice acelera búsquedas; una transacción garantiza que un conjunto de cambios se aplique entero o no se aplique. Estos conceptos aparecen en cualquier sistema de retrieval con metadatos, en cualquier dashboard de coste y en cualquier evaluación que necesite cruzar resultados con usuarios.",
                        "Aprende a leer un esquema antes de escribir consultas. Identifica la clave primaria, las claves foráneas, los campos nulos y las cardinalidades. La mayoría de los errores de datos no vienen de una consulta difícil, sino de una relación mal entendida: un usuario que aparece duplicado, un documento con dos versiones, una fecha en zona horaria incorrecta. DDIA explica por qué estos detalles importan a escala.",
                        "No normalices por moda ni desnormalices por pánico. Normaliza cuando la integridad sea crítica; desnormaliza cuando la lectura lo exija y tengas un proceso para mantener la coherencia. En un proyecto pequeño, empieza simple: una tabla de documentos, una de chunks, una de evaluaciones y una de trazas. Añade complejidad cuando el dolor sea real.",
                    ],
                },
                {
                    "h": "Analítica y pipelines",
                    "p": [
                        "Para analizar, necesitas algo más que `SELECT *`. Aprende `GROUP BY`, `HAVING`, `JOIN`, subconsultas, CTEs y funciones de ventana. Con eso puedes responder preguntas como: ¿qué documentos se recuperan más?, ¿qué consultas fallan más?, ¿cómo cambia el coste por usuario?, ¿qué versión del prompt tiene mejor fidelidad? Esas preguntas son el corazón de un sistema que mejora.",
                        "En local, DuckDB te permite analizar archivos CSV o Parquet con SQL sin montar un servidor. Para transformaciones repetibles, dbt organiza modelos SQL con pruebas y documentación. Para orquestar, Airflow o un cron bien hecho pueden bastar al principio. No empieces con Kafka y Spark si tu volumen cabe en un portátil; empieza con lo que puedas operar.",
                        "La calidad de datos se prueba, no se supone. Define checks: que no haya documentos vacíos, que las fechas sean válidas, que los chunks no superen el límite, que no haya duplicados exactos, que los embeddings tengan la dimensión correcta. Un pipeline que falla silenciosamente es peor que uno que se detiene con un error claro.",
                    ],
                },
                {
                    "h": "Datos para LLM",
                    "p": [
                        "Un sistema RAG necesita algo más que texto: necesita metadatos. Fuente, título, fecha, versión, idioma, permisos y sección permiten filtrar, citar y depurar. Sin metadatos, el retrieval no puede respetar permisos ni distinguir una política vigente de una obsoleta. El chunking y la indexación se apoyan en esa estructura, no solo en la similitud semántica.",
                        "La privacidad empieza en el esquema. Si guardas datos personales, decide dónde viven, quién accede, cuánto tiempo se conservan y cómo se eliminan. Un índice vectorial también contiene información sensible: un embedding puede filtrar contenido y una consulta puede revelar intenciones. La documentación de pgvector y de tu base de datos te ayuda a elegir índices y permisos, pero la política es tuya.",
                        "El objetivo de este módulo no es convertirte en data engineer. Es que puedas construir la capa de datos de tu proyecto sin depender de otra persona para cada consulta. Un AI engineer que sabe SQL puede diagnosticar un RAG en una tarde; uno que no, espera a que alguien le prepare un CSV.",
                    ],
                },
            ],
            "brief": [
                "Tablas, claves, joins, índices y transacciones son la base de todo sistema con datos",
                "SQL analítico con CTEs y ventanas responde a las preguntas que mejoran el producto",
                "DuckDB, dbt y checks de calidad bastan para empezar sin sobreingeniería",
                "Los metadatos y la privacidad se diseñan en el esquema, no se añaden al final",
            ],
            "keys": [
                "Lee el esquema y las cardinalidades antes de escribir la consulta.",
                "Practica joins, agregaciones, CTEs y funciones de ventana hasta que sean automáticos.",
                "Define checks de calidad para documentos, chunks, embeddings y fechas.",
                "Incluye metadatos de fuente, versión, permisos y fecha en el índice.",
                "Elige la herramienta más simple que puedas operar con tu volumen actual.",
            ],
            "example": "Un equipo descubre que su RAG cita una política de 2023 en lugar de la de 2025. La causa no es el modelo: el índice tiene dos versiones del documento y el chunking no guardó la fecha. Añaden un campo `version` y `effective_date`, filtran por vigencia y crean un check que impide indexar un documento sin fecha. El problema se resuelve en la capa de datos, no en el prompt.",
            "caution": "No uses SQL para todo. Si necesitas búsqueda semántica, combina la base relacional con un índice vectorial; si necesitas analítica pesada, usa una herramienta columnar. La elección depende del patrón de acceso, no de la moda.",
            "route": {
                "books": [
                    "Designing Data-Intensive Applications: capítulos 2–3 y 10–11.",
                    "Designing Machine Learning Systems: capítulos de datos y features.",
                    "AI Engineering: capítulo 8, ingeniería de datos para LLMs.",
                ],
                "all": [
                    "Curso Datos Intensivos, módulos 1–3.",
                    "Curso Diseño de Sistemas de ML, módulo de datos.",
                    "Curso AI Engineering, módulo de datos.",
                ],
                "build": "Un esquema para documentos, chunks, evaluaciones y trazas; diez consultas de negocio y tres checks de calidad.",
                "done": "Puedes responder cinco preguntas con SQL y detectar tres problemas de datos en tu propio corpus.",
            },
            "sources": [
                "Libros: Designing Data-Intensive Applications (Kleppmann y Riccomini), Designing Machine Learning Systems (Chip Huyen), AI Engineering (Chip Huyen).",
                "Oficial: https://www.postgresql.org/docs/ · https://duckdb.org/docs/ · https://docs.getdbt.com/",
                "Vectorial: https://github.com/pgvector/pgvector",
                "Cursos: Datos Intensivos, Diseño de Sistemas de ML y AI Engineering.",
            ],
            "search": "sql datos postgresql duckdb dbt pgvector esquema joins calidad metadatos privacidad",
        },
        {
            "id": "rutaaim2l3",
            "lnum": 3,
            "title": "Git, Docker y CI: reproducible o no existe",
            "minutes": 12,
            "lead": "Un proyecto que solo funciona en tu portátil no es un proyecto: es una anécdota. La reproducibilidad es una señal de contratación porque demuestra que sabes trabajar con otras personas, automatizar lo repetible y recuperarte de un fallo. Git, Docker y CI son el mínimo para que tu trabajo sea verificable.",
            "diagram": ("flow", ["Commit", "CI", "Imagen", "Deploy", "Monitor"]),
            "caption": "Cada cambio recorre el mismo camino. Si un paso es manual y no está documentado, la reproducibilidad se rompe.",
            "sections": [
                {
                    "h": "Git y revisión",
                    "p": [
                        "Git no es solo `commit` y `push`. Es la forma de contar la historia de un proyecto: ramas para aislar cambios, commits pequeños con mensajes claros, pull requests para revisar y un historial que permita entender por qué se tomó una decisión. Un reclutador técnico mira tus commits para ver cómo trabajas, no solo qué entregaste.",
                        "Aprende a resolver un conflicto, a rebobinar un cambio, a usar `.gitignore` y a no commitear secretos. Nunca subas claves, tokens ni archivos `.env`. Si un secreto se cuela, no basta con borrarlo en el siguiente commit: hay que rotarlo y limpiar el historial. La seguridad empieza en el repositorio.",
                        "La revisión de código es una habilidad. Escribe descripciones de PR con contexto, capturas y pasos de prueba. Revisa el código de otros con preguntas, no con sentencias. En una entrevista, contar cómo detectaste un bug en revisión o cómo mejoraste un proceso demuestra seniority más que enumerar herramientas.",
                    ],
                },
                {
                    "h": "Docker sin misterio",
                    "p": [
                        "Un contenedor empaqueta una aplicación con sus dependencias y su configuración para que se ejecute igual en tu máquina, en CI y en el servidor. Un Dockerfile mínimo tiene una imagen base, un directorio de trabajo, la instalación de dependencias, la copia del código y un comando de arranque. Usa multi-stage build para separar la construcción de la ejecución y reducir el tamaño.",
                        "No ejecutes como root si puedes evitarlo. Fija versiones de imágenes y dependencias. Pasa la configuración por variables de entorno, no por archivos dentro de la imagen. Usa `.dockerignore` para no copiar `.git`, entornos virtuales ni datos. Para el desarrollo local, `docker compose` levanta la API, la base de datos y el índice vectorial con un solo comando.",
                        "Docker no resuelve la observabilidad ni la seguridad por sí solo. Un contenedor sigue necesitando logs, métricas, healthchecks y límites de recursos. Pero resuelve una parte crítica: que otra persona pueda reproducir tu entorno sin una lista de instrucciones imposibles de seguir.",
                    ],
                },
                {
                    "h": "CI y despliegue",
                    "p": [
                        "Integración continua significa que cada push ejecuta automáticamente lint, tests y build. Si falla, el cambio no se mergea. GitHub Actions es suficiente para empezar: un workflow que instala dependencias, ejecuta `pytest`, construye la imagen y, si todo pasa, la publica o la despliega. El valor no es la herramienta, sino la garantía de que el repositorio siempre está en un estado conocido.",
                        "El despliegue puede ser modesto: un servicio gestionado, una máquina pequeña o una plataforma con deploy desde Git. No necesitas Kubernetes para un portfolio. Necesitas una URL pública, un proceso de despliegue documentado y una forma de volver atrás. Si el despliegue falla, ¿cómo restauras la versión anterior? Esa respuesta vale más que un clúster que no sabes operar.",
                        "Añade un monitor básico: healthcheck, logs estructurados y una alerta si el servicio deja de responder. Con eso ya puedes detectar el fallo más común, que el servicio esté caído. La observabilidad avanzada llega en el módulo 6; aquí basta con no volar a ciegas.",
                    ],
                },
            ],
            "brief": [
                "Git cuenta la historia del proyecto; los commits y PRs también se evalúan",
                "Docker elimina la excusa «funciona en mi máquina» si el Dockerfile está cuidado",
                "CI ejecuta lint, tests y build en cada push; el despliegue debe tener rollback",
                "No necesitas Kubernetes para un portfolio: necesitas una URL y un proceso reproducible",
            ],
            "keys": [
                "Commits pequeños, mensajes claros y PRs con contexto y pasos de prueba.",
                "Nunca commitees secretos; usa variables de entorno y rota lo que se filtre.",
                "Fija versiones y usa multi-stage builds; no ejecutes como root.",
                "CI debe fallar el build si los tests fallan, no solo avisar.",
                "Documenta cómo desplegar y cómo volver a la versión anterior.",
            ],
            "example": "Una candidata presenta un RAG que solo funciona en su portátil. El entrevistador pide ejecutarlo. Faltan variables de entorno, la versión de Python es distinta y la base vectorial no está. La candidata pierde la oportunidad, no por el RAG, sino por la reproducibilidad. En la siguiente iteración añade Docker Compose, un README con tres comandos y CI. La segunda demo funciona en la máquina del entrevistador en cinco minutos.",
            "caution": "No sobreingenierices el despliegue. Un Kubernetes mal configurado es peor que un servicio gestionado bien documentado. Elige la complejidad que puedas operar y explicar.",
            "route": {
                "books": [
                    "The Software Engineer's Guidebook: capítulos de trabajo en equipo.",
                    "Fundamentals of Software Architecture: características operativas.",
                    "System Design Interview: despliegue, escalado y fallos.",
                ],
                "all": [
                    "Curso Software Engineer, módulos de práctica.",
                    "Curso Fundamentos de Arquitectura, módulos 3–4.",
                    "Curso System Design, módulos de escalabilidad.",
                ],
                "build": "Un repositorio con Docker Compose, CI en GitHub Actions y un despliegue público pequeño.",
                "done": "Un clon limpio se ejecuta en menos de diez minutos; CI pasa; el rollback está documentado.",
            },
            "sources": [
                "Libros: The Software Engineer's Guidebook, Fundamentals of Software Architecture, System Design Interview.",
                "Oficial: https://git-scm.com/doc · https://docs.docker.com/ · https://docs.github.com/en/actions",
                "Orquestación: https://kubernetes.io/docs/ (solo si el proyecto lo justifica).",
                "Cursos: Software Engineer, Fundamentos de Arquitectura y System Design.",
            ],
            "search": "git docker ci github actions despliegue reproducible contenedor rollback secretos",
        },
    ],
    "quiz": {
        "id": "rutaaim2q",
        "title": "Cierre del módulo 02",
        "summary": [
            "Una API de IA es un contrato con validación, errores, timeouts y documentación.",
            "SQL y calidad de datos son necesarios para depurar retrieval, evals y coste.",
            "Git, Docker y CI convierten un proyecto local en algo que otra persona puede ejecutar.",
            "La reproducibilidad y el rollback son señales de madurez más fuertes que la cantidad de herramientas.",
        ],
        "questions": [
            {
                "q": "¿Qué debe validar una API de generación antes de llamar al modelo?",
                "options": [
                    "Solo que el usuario esté autenticado",
                    "Tamaño y forma de la entrada, límites y campos obligatorios",
                    "El color del botón de la interfaz",
                    "La marca del modelo",
                ],
                "answer": 1,
                "why": "Validar entrada y límites evita errores costosos y respuestas 500; el contrato debe estar en el esquema.",
            },
            {
                "q": "¿Por qué SQL es relevante para un AI engineer?",
                "options": [
                    "Porque sustituye a los embeddings",
                    "Porque permite diagnosticar datos, retrieval, coste y evaluación con evidencia",
                    "Porque es obligatorio para entrenar transformers",
                    "Porque evita escribir tests",
                ],
                "answer": 1,
                "why": "Los sistemas de IA se apoyan en datos; sin consultas y checks no puedes explicar por qué falla o mejora.",
            },
            {
                "q": "¿Qué hace que un proyecto sea reproducible?",
                "options": [
                    "Tener un notebook con celdas ejecutadas",
                    "Un clon limpio que se instala y ejecuta con pasos documentados y dependencias fijadas",
                    "Usar Kubernetes siempre",
                    "Tener muchas capturas de pantalla",
                ],
                "answer": 1,
                "why": "La reproducibilidad se demuestra cuando otra persona puede ejecutar el proyecto desde cero sin instrucciones implícitas.",
            },
            {
                "q": "¿Cuál es el mínimo de CI para un portfolio?",
                "options": [
                    "Un botón manual que compile",
                    "Lint, tests y build automáticos en cada push",
                    "Solo un README",
                    "Un servidor propio con Kubernetes",
                ],
                "answer": 1,
                "why": "CI debe verificar automáticamente que el repositorio sigue en un estado conocido; el despliegue puede ser simple.",
            },
        ],
        "exercises": [
            "Construye un endpoint FastAPI con validación, timeout y un test que simule un fallo del modelo.",
            "Escribe cinco consultas SQL sobre un corpus propio y tres checks de calidad de datos.",
            "Dockeriza el proyecto, añade CI y documenta cómo desplegar y cómo volver atrás.",
        ],
        "search": "api python sql docker git ci reproducibilidad despliegue tests",
    },
}
