"""Contenido del curso «Ruta AI Engineer · Edición esencial».

Cada módulo vive en modulos/mNN.py y expone un diccionario MODULE.
Este archivo los reúne y añade los metadatos del curso y el glosario.
"""

from modulos import m01, m02, m03, m04, m05, m06, m07

MODULES = [
    m01.MODULE,
    m02.MODULE,
    m03.MODULE,
    m04.MODULE,
    m05.MODULE,
    m06.MODULE,
    m07.MODULE,
]

COURSE = {
    "title": "Ruta AI Engineer",
    "brand": "RUTA",
    "subtitle": "De tus libros y cursos a un empleo · Edición esencial",
    "tagline": "Un plan, dos caminos, un portfolio",
    "description": (
        "Curso puente para convertir una biblioteca de 16 libros y 17 cursos en un plan de 90 días: "
        "qué leer, en qué orden, qué construir y cómo demostrarlo. Dos itinerarios (solo libros y todo en uno), "
        "fuentes oficiales para los huecos y un portfolio de tres proyectos para cambiar de empleo."
    ),
    "book": "tu biblioteca de 16 libros y 17 cursos",
    "author": "Varios autores y documentación oficial",
    "pdf": "Ruta-AI-Engineer-Esencial.pdf",
    "year": "2026",
}

# Glosario: (término, definición breve, id de lección donde se desarrolla)
GLOSARIO = [
    ("90 días", "Horizonte de trabajo del itinerario intensivo: 12 semanas, tres proyectos y una campaña de entrevistas.", "rutaaim1l2"),
    ("Agente", "Sistema que interpreta un objetivo, decide pasos, usa herramientas y observa el resultado antes de continuar.", "rutaaim5l1"),
    ("AI engineer", "Perfil que construye productos sobre modelos existentes: retrieval, prompts, agentes, evals y despliegue.", "rutaaim1l1"),
    ("Alucinación", "Afirmación plausible pero no respaldada por la evidencia disponible o por los datos del sistema.", "rutaaim3l1"),
    ("API", "Interfaz tipada que permite a otros sistemas enviar peticiones y recibir respuestas con un contrato claro.", "rutaaim2l1"),
    ("Async", "Modelo de concurrencia que permite esperar operaciones de red sin bloquear el hilo de ejecución.", "rutaaim2l1"),
    ("Benchmark", "Prueba estandarizada para comparar modelos; útil como filtro, insuficiente para decidir en tu dominio.", "rutaaim3l1"),
    ("Búsqueda híbrida", "Recuperación que combina coincidencia léxica y similitud semántica para cubrir términos exactos y paráfrasis.", "rutaaim4l2"),
    ("Checkpoint", "Punto de control semanal o por módulo donde se verifica un entregable antes de avanzar.", "rutaaim1l3"),
    ("Chunking", "División de documentos en fragmentos recuperables, con tamaño, solapamiento y metadatos definidos.", "rutaaim4l1"),
    ("CI/CD", "Automatización de pruebas, construcción y despliegue que garantiza que cada cambio se pueda reproducir.", "rutaaim2l3"),
    ("Context engineering", "Disciplina de seleccionar, ordenar, comprimir y presupuestar la información que recibe el modelo.", "rutaaim4l3"),
    ("Coste por tarea", "Gasto total de completar una tarea con calidad aceptable, incluidos tokens, herramientas, reintentos y revisión.", "rutaaim7l1"),
    ("Docker", "Tecnología de contenedores que empaqueta una aplicación con sus dependencias para ejecutarla en cualquier entorno.", "rutaaim2l3"),
    ("Embedding", "Representación vectorial de un texto que permite medir similitud semántica y recuperar documentos.", "rutaaim4l1"),
    ("Entregable", "Artefacto verificable que demuestra una habilidad: repositorio, demo, informe, evaluación o caso escrito.", "rutaaim1l3"),
    ("Eval", "Prueba reproducible que mide si un sistema cumple un criterio de calidad, seguridad o coste.", "rutaaim6l1"),
    ("Evaluación offline", "Medición con un conjunto fijo de casos antes de desplegar, para comparar versiones sin usuarios reales.", "rutaaim6l1"),
    ("Evaluación online", "Medición con tráfico real mediante experimentos, feedback, muestreo y monitorización continua.", "rutaaim6l1"),
    ("Evidencia", "Dato, traza, métrica o artefacto que respalda una afirmación sobre el sistema; sin evidencia no hay aprendizaje.", "rutaaim1l3"),
    ("FastAPI", "Framework de Python para construir APIs tipadas, validadas y documentadas con OpenAPI.", "rutaaim2l1"),
    ("Fine-tuning", "Ajuste supervisado de un modelo con ejemplos para fijar formato, estilo o conducta; no es una base de datos.", "rutaaim3l3"),
    ("Fuente oficial", "Documentación del proveedor, estándar o proyecto que define el comportamiento de una tecnología.", "rutaaim1l1"),
    ("Git", "Sistema de control de versiones distribuido que registra cambios, ramas y revisiones de un proyecto.", "rutaaim2l3"),
    ("Golden set", "Conjunto curado de casos representativos y difíciles que sirve como referencia para evaluar cambios.", "rutaaim6l1"),
    ("Gobernanza", "Roles, políticas, evidencias y controles que permiten operar un sistema de IA de forma responsable.", "rutaaim6l3"),
    ("GPU", "Acelerador especializado en operaciones matriciales que domina el coste de entrenamiento e inferencia.", "rutaaim7l1"),
    ("Guardrail", "Control que limita entradas, salidas o acciones para reducir riesgos conocidos de un sistema.", "rutaaim5l3"),
    ("Human-in-the-loop", "Diseño que introduce revisión o aprobación humana en los pasos irreversibles o de alto riesgo.", "rutaaim5l2"),
    ("Índice vectorial", "Estructura que almacena embeddings y permite recuperar los vectores más cercanos a una consulta.", "rutaaim4l1"),
    ("Inferencia", "Ejecución del modelo para producir una respuesta; su coste y latencia dependen de tokens, hardware y batching.", "rutaaim7l1"),
    ("Itinerario", "Secuencia de estudio y práctica adaptada a los recursos disponibles: solo libros o todo en uno.", "rutaaim1l2"),
    ("Juez automático", "Modelo que puntúa salidas según una rúbrica; aporta escala, pero requiere calibración y control de sesgos.", "rutaaim6l1"),
    ("Kubernetes", "Orquestador de contenedores para desplegar, escalar y recuperar servicios; útil cuando la operación lo justifica.", "rutaaim2l3"),
    ("Latencia", "Tiempo entre una petición y la respuesta, medido en percentiles y descompuesto por etapas.", "rutaaim7l1"),
    ("LLM", "Modelo de lenguaje grande que estima la probabilidad del siguiente token y genera texto de forma autorregresiva.", "rutaaim3l1"),
    ("LLMOps", "Marco operativo para desplegar, evaluar, monitorizar y gobernar aplicaciones basadas en modelos de lenguaje.", "rutaaim6l2"),
    ("MCP", "Protocolo abierto para conectar modelos con herramientas, recursos y prompts de forma estandarizada.", "rutaaim5l1"),
    ("Memoria", "Mecanismo que conserva información entre pasos o sesiones para dar continuidad y personalizar respuestas.", "rutaaim5l2"),
    ("Métrica", "Medida cuantitativa que representa un aspecto del sistema; debe estar ligada a una decisión.", "rutaaim6l1"),
    ("MLOps", "Disciplina de operación de modelos entrenados: pipelines, registros, despliegue, deriva y reentrenamiento.", "rutaaim6l2"),
    ("Modelo abierto", "Modelo cuyos pesos se pueden descargar y ejecutar en infraestructura propia, sujeto a su licencia.", "rutaaim3l1"),
    ("Modelo propietario", "Modelo consumido como servicio gestionado, sin acceso a los pesos ni control directo de la infraestructura.", "rutaaim3l1"),
    ("Multiagente", "Arquitectura con varios agentes especializados que colaboran o se transfieren tareas; solo si aporta una separación real.", "rutaaim5l2"),
    ("Observabilidad", "Capacidad de reconstruir qué hizo el sistema, con qué contexto, fuentes, herramientas, coste y resultado.", "rutaaim6l2"),
    ("OWASP LLM Top 10", "Catálogo de referencia de los riesgos más comunes en aplicaciones con modelos de lenguaje.", "rutaaim6l3"),
    ("pgvector", "Extensión de PostgreSQL que añade tipos y búsqueda vectorial para RAG sin salir de la base de datos relacional.", "rutaaim4l1"),
    ("Portfolio", "Conjunto de proyectos y casos que demuestran capacidad de construir, medir y explicar sistemas reales.", "rutaaim7l2"),
    ("Prompt", "Entrada que define instrucciones, contexto, ejemplos y formato esperado; funciona como contrato de interfaz.", "rutaaim3l2"),
    ("Prompt injection", "Ataque que introduce instrucciones maliciosas en datos o mensajes para desviar el comportamiento del sistema.", "rutaaim6l3"),
    ("Proyecto ancla", "Proyecto profundo que demuestra las habilidades centrales del puesto y del que cuelgan variantes y entrevistas.", "rutaaim7l2"),
    ("RAG", "Generación aumentada por recuperación: buscar evidencia relevante y usarla como contexto antes de responder.", "rutaaim4l1"),
    ("Recall@k", "Proporción de casos en los que la evidencia correcta aparece entre los primeros k resultados recuperados.", "rutaaim4l2"),
    ("Reranking", "Reordenación de candidatos recuperados con un modelo más costoso para priorizar la evidencia útil.", "rutaaim4l2"),
    ("Retrieval", "Proceso de seleccionar la evidencia que se enviará al modelo; la mayoría de fallos de RAG empiezan aquí.", "rutaaim4l1"),
    ("Ruta", "Plan que conecta objetivos, fuentes, práctica, evidencia y entrevistas en una secuencia temporal.", "rutaaim1l2"),
    ("SLO", "Objetivo interno y medible que define el nivel de servicio que el equipo se compromete a sostener.", "rutaaim6l2"),
    ("SQL", "Lenguaje declarativo para consultar, unir y agregar datos relacionales; base para depurar retrieval y métricas.", "rutaaim2l2"),
    ("Structured output", "Respuesta del modelo validada contra un esquema (JSON, Pydantic) para que pueda consumirla un programa.", "rutaaim3l2"),
    ("System design", "Disciplina de diseñar componentes, interfaces, datos, escalado y fallos de un sistema bajo restricciones.", "rutaaim7l3"),
    ("Token", "Unidad mínima de texto que el modelo procesa; determina coste, latencia y límites de contexto.", "rutaaim3l1"),
    ("Tool calling", "Mecanismo por el que el modelo solicita ejecutar una función con argumentos validados y recibe el resultado.", "rutaaim5l1"),
    ("Tracing", "Registro correlacionado de pasos, prompts, retrieval, herramientas y coste para reconstruir una petición.", "rutaaim6l2"),
    ("Transformer", "Arquitectura basada en autoatención que procesa secuencias en paralelo y captura dependencias largas.", "rutaaim3l1"),
    ("Vector database", "Sistema especializado en almacenar embeddings y buscar vecinos cercanos a escala.", "rutaaim4l1"),
    ("Ventana de contexto", "Cantidad máxima de tokens que el modelo puede considerar en una llamada; es un presupuesto, no un almacén.", "rutaaim3l1"),
    ("vLLM", "Motor de inferencia de código abierto optimizado para serving de LLMs con batching y gestión de KV cache.", "rutaaim7l1"),
    ("Workflow", "Secuencia determinista de pasos que resuelve una tarea sin que el modelo decida el camino.", "rutaaim5l2"),
]
