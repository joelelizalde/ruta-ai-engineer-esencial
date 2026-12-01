MODULE = {
    "num": "03",
    "title": "Núcleo LLM",
    "sub": "Cómo piensa el modelo, cómo se le pide y cuándo intervenir",
    "lessons": [
        {
            "id": "rutaaim3l1",
            "lnum": 1,
            "title": "Qué ocurre dentro del transformer",
            "minutes": 13,
            "lead": "No necesitas entrenar un modelo para trabajar con él, pero sí entender qué hace con tu texto. Un transformer convierte tokens en vectores, los mezcla con atención y produce una distribución sobre el siguiente token. Esa cadena explica los límites que vas a encontrar todos los días: contexto finito, conocimiento congelado, coste por token y alucinaciones plausibles.",
            "diagram": ("attention", ["El", "modelo", "lee", "todo", "el", "contexto"]),
            "caption": "Cada posición atiende a las anteriores para construir una representación del contexto; la última predice el siguiente token.",
            "sections": [
                {
                    "h": "De texto a tokens y de tokens a vectores",
                    "p": [
                        "El modelo no ve letras ni palabras: ve tokens, unidades que un tokenizador extrae del texto. Un token puede ser una palabra completa, un fragmento o un signo. La frase «ingeniería de datos» se convierte en una secuencia de identificadores, y cada identificador se proyecta en un vector de cientos o miles de dimensiones. Ese vector es la representación inicial del token, sin contexto todavía.",
                        "A esa representación se le suma información de posición, porque la atención por sí sola no distingue el orden. Después, cada capa aplica atención y una red feed-forward con conexiones residuales y normalización. La atención decide qué posiciones mirar; la red feed-forward transforma la información reunida. Repetir ese bloque decenas de veces produce representaciones cada vez más contextuales: la palabra «banco» acaba significando cosas distintas según si el contexto habla de dinero o de un parque.",
                        "La salida final se proyecta sobre el vocabulario y se convierte en una probabilidad para cada token posible. El modelo elige uno, lo añade a la secuencia y repite el proceso. Por eso se dice que es autorregresivo: genera un token cada vez, condicionado por todo lo anterior. Comprender este bucle evita dos errores frecuentes: creer que el modelo consulta una base de datos y creer que «piensa» antes de escribir.",
                    ],
                },
                {
                    "h": "Atención, contexto y caché",
                    "p": [
                        "La autoatención compara cada token con los anteriores mediante consultas, claves y valores. El resultado es una mezcla ponderada: lo relevante pesa más, lo irrelevante menos. En un modelo causal, cada posición solo puede mirar hacia atrás, de modo que la predicción no hace trampa. Las múltiples cabezas de atención permiten capturar relaciones distintas en paralelo: sintaxis, correferencia, formato o proximidad.",
                        "La ventana de contexto es el número máximo de tokens que el modelo puede considerar en una llamada. No es un almacén gratuito: cada token de entrada ocupa memoria y aumenta el coste. Además, la atención crece de forma cuadrática con la longitud, y la calidad no se mantiene igual en todo el rango. La evidencia práctica muestra que la información situada en el medio de contextos muy largos se recupera peor que la del principio o el final; por eso el orden de lo que envías importa.",
                        "Para acelerar la generación, los motores de inferencia guardan la caché de claves y valores de los tokens ya procesados. Esa caché evita recalcular el prefijo en cada paso, pero consume memoria y condiciona el batching. Cuando un proveedor cobra menos por tokens cacheados o cuando un motor como vLLM presume de rendimiento, está hablando de esta estructura. Entenderla te ayuda a razonar sobre latencia y coste sin mitología.",
                    ],
                },
                {
                    "h": "Por qué se equivoca y qué puedes controlar",
                    "p": [
                        "Un modelo de lenguaje no está optimizado para decir la verdad, sino para producir continuaciones probables. Si el contexto no contiene la respuesta, generará algo plausible a partir de patrones. Eso es una alucinación, y no se arregla pidiendo «sé preciso»: se reduce aportando evidencia, permitiendo decir «no lo sé», validando la salida y midiendo la fidelidad. La temperatura y el muestreo cambian la variedad, no la verdad.",
                        "El conocimiento del modelo está congelado en la fecha de entrenamiento y no incluye tus datos privados. Tampoco recuerda entre llamadas salvo que tú le envíes el historial o lo guardes en un sistema externo. Estas limitaciones son de diseño, no bugs. Un AI engineer no las niega: las compensa con retrieval, herramientas, memoria explícita y una evaluación que detecte cuándo el sistema falla.",
                        "Lo que sí controlas es el contexto, la instrucción, el formato de salida, la temperatura, el modelo elegido y la validación posterior. También controlas la observabilidad: guardar la versión del prompt, los documentos recuperados y la respuesta permite reconstruir un fallo. La diferencia entre un prototipo y un sistema útil no está en saber más teoría del transformer, sino en usar esa teoría para presupuestar contexto y diseñar verificaciones.",
                    ],
                },
            ],
            "brief": [
                "El modelo tokeniza, embebe, mezcla con atención y predice el siguiente token",
                "La ventana de contexto es un presupuesto de memoria, coste y calidad, no un almacén",
                "La caché KV acelera la generación y explica parte del coste y la latencia",
                "El conocimiento está congelado y no recuerda entre llamadas: retrieval y memoria lo compensan",
            ],
            "keys": [
                "Un LLM estima el siguiente token; no consulta una verdad almacenada.",
                "La atención mezcla información del contexto, pero no garantiza que sea correcta.",
                "Cada token de contexto cuesta dinero, latencia y capacidad de atención.",
                "La alucinación se reduce con evidencia, validación y permiso explícito para no responder.",
                "Controlas contexto, prompt, formato, modelo y evaluación; empieza por ahí.",
            ],
            "example": "Un equipo construye un asistente que responde sobre el manual de producto. La primera versión mete el manual entero en el prompt. Funciona con manuales pequeños, pero con uno de 400 páginas la latencia se dispara y las respuestas ignoran las secciones centrales. La solución no es un modelo más grande: es chunking, retrieval y citas. El problema era de contexto, no de inteligencia.",
            "caution": "No interpretes la atención como una explicación causal de la respuesta. Los pesos de atención son una señal útil, pero no una prueba de por qué el modelo dijo lo que dijo. Para depurar, correlaciona la salida con el contexto recuperado y con pruebas reproducibles.",
            "route": {
                "books": [
                    "Build a Large Language Model: capítulos 2–3, tokens, atención y arquitectura.",
                    "The Hundred-Page Language Models Book: capítulos de transformers y contexto.",
                    "Hands-On Large Language Models: capítulos 1–2, fundamentos y tokens.",
                    "Modelos de Lenguaje: módulos de arquitectura y generación.",
                ],
                "all": [
                    "Curso Construye un LLM, módulos 1–2.",
                    "Curso Modelos de Lenguaje, módulos 1–3.",
                    "Curso LLM en la práctica, módulo 1.",
                ],
                "build": "Un notebook que tokenice un texto, muestre la longitud en tokens y compare la misma pregunta con contexto corto y largo.",
                "done": "Puedes explicar tokens, atención, ventana de contexto y alucinación con un ejemplo propio medido en tokens.",
            },
            "sources": [
                "Libros: Build a Large Language Model (Sebastian Raschka), The Hundred-Page Language Models Book (Andriy Burkov), Hands-On Large Language Models (Alammar y Grootendorst).",
                "Paper fundacional: https://arxiv.org/abs/1706.03762 (Attention Is All You Need).",
                "Documentación oficial: https://huggingface.co/learn/nlp-course y https://huggingface.co/docs/tokenizers/.",
                "Cursos: Construye un LLM, Modelos de Lenguaje y LLM en la práctica.",
            ],
            "search": "transformer tokens atención embeddings ventana contexto kv cache alucinación sampling",
        },
        {
            "id": "rutaaim3l2",
            "lnum": 2,
            "title": "Prompting como contrato de interfaz",
            "minutes": 12,
            "lead": "Un prompt no es una frase ingeniosa: es la interfaz entre tu producto y un modelo probabilístico. Define qué debe hacer, con qué información, en qué formato y qué hacer cuando no pueda. Si no se puede versionar, probar y validar, no es un prompt de producción: es una sugerencia.",
            "diagram": ("flow", ["Instrucción", "Contexto", "Formato", "Validación", "Respuesta"]),
            "caption": "El prompt fija la tarea y el contexto; el esquema y la validación convierten la salida en un contrato ejecutable.",
            "sections": [
                {
                    "h": "Instrucción, contexto y ejemplos",
                    "p": [
                        "Una instrucción útil dice el rol, la tarea, el público y el criterio de éxito. «Resume este texto» es ambiguo; «resume en cinco bullets para un responsable de operaciones, conserva cifras y fechas, y no inventes datos que no aparezcan» es verificable. Cuanto más claro es el criterio, más fácil es evaluar y más difícil es que el modelo rellene huecos con invención.",
                        "El contexto debe ser relevante y suficiente, no maximalista. Incluye las definiciones que el modelo no puede conocer, los documentos que debe citar y los ejemplos de formato. Los ejemplos de pocas tiradas (few-shot) son útiles cuando el patrón es difícil de describir, pero consumen tokens y pueden sesgar la respuesta hacia el ejemplo. Úsalos para enseñar formato o criterio, no para esconder una regla que debería estar en código.",
                        "Separa instrucciones de datos. Si pegas un documento y una orden en el mismo bloque, el modelo puede confundir el contenido con la instrucción; es la base de la inyección de prompt indirecta. Usa delimitadores claros, etiquetas y una jerarquía explícita. La documentación de los proveedores recomienda estructurar el prompt y decir explícitamente qué parte es datos y qué parte es política.",
                    ],
                },
                {
                    "h": "Salida estructurada y validación",
                    "p": [
                        "Siempre que un programa vaya a consumir la respuesta, pide una estructura. JSON con un esquema, campos obligatorios y tipos definidos. Pydantic te permite declarar ese esquema en Python y validar la salida; muchas APIs ofrecen modos de salida estructurada que restringen la generación al esquema. Aun así, valida siempre en tu lado: el proveedor puede cambiar, el modelo puede fallar y la red puede truncar.",
                        "Diseña la respuesta para el consumidor. Si el usuario necesita una frase, no devuelvas un JSON gigante; si el sistema necesita una decisión, devuelve un campo `decision` con valores permitidos y un campo `reason`. Incluye un campo para la incertidumbre o para las fuentes. Un esquema bien pensado reduce el código de limpieza y hace que los errores sean visibles en lugar de silenciosos.",
                        "Versiona los prompts como versionas el código. Guárdalos en un archivo o en una tabla con un identificador, un cambio y una fecha. Asocia cada respuesta a la versión que la produjo. Cuando una métrica empeora, necesitas saber si cambió el modelo, el prompt, el retrieval o los datos. Sin versión, la depuración se convierte en arqueología.",
                    ],
                },
                {
                    "h": "Qué se evalúa y qué se olvida",
                    "p": [
                        "Un prompt de producción se evalúa con casos: fáciles, ambiguos, adversarios y vacíos. Mide si sigue el formato, si cita, si se niega cuando no hay evidencia y si es estable entre ejecuciones. La temperatura cero reduce la variación, pero no la elimina; los proveedores pueden cambiar el modelo detrás de un alias. Fija versiones cuando la estabilidad sea crítica y prueba antes de actualizar.",
                        "No optimices prompts a ojo con una sola pregunta. Crea un conjunto de diez a treinta casos, ejecuta cada cambio contra todos y compara. Un prompt que mejora un caso y empeora cinco no es una mejora. Esta disciplina es la misma que se aplica al código y es la que separa a quien «juega con prompts» de quien construye un sistema.",
                        "El prompting no sustituye al producto. Si la tarea requiere datos actualizados, usa retrieval; si requiere acciones, usa herramientas con permisos; si requiere un formato estricto, usa un esquema; si requiere un estilo muy consistente, considera fine-tuning. El prompt es la capa de intención, no la solución universal.",
                    ],
                },
            ],
            "brief": [
                "Una instrucción de producción define tarea, público, criterio y comportamiento ante la duda",
                "El contexto debe ser relevante y delimitado; los datos no son instrucciones",
                "Salida estructurada con esquema y validación en tu lado, siempre",
                "Versiona prompts y evalúalos con un conjunto de casos, no con una pregunta suelta",
            ],
            "keys": [
                "Si no puedes verificar el cumplimiento, la instrucción es demasiado vaga.",
                "Delimita datos e instrucciones para reducir inyección y confusión.",
                "Pide JSON solo cuando aporte; valida con Pydantic o equivalente.",
                "Cada respuesta debe poder rastrearse a una versión de prompt y modelo.",
                "El prompt no compensa falta de datos, herramientas o formato.",
            ],
            "example": "Una empresa pide a un modelo que clasifique tickets en cinco categorías. La primera versión devuelve texto libre y el equipo hace expresiones regulares. Un mes después, el modelo cambia y las reglas fallan. La segunda versión usa un esquema con una categoría enumerada, un campo de confianza y una validación que rechaza valores fuera del conjunto. El código de limpieza desaparece y los errores se ven en la métrica.",
            "caution": "No pidas al modelo que «no alucine» como única defensa. Es una instrucción, no un mecanismo. La defensa real combina evidencia recuperada, permisos para no responder, validación de salida y evaluación de fidelidad.",
            "route": {
                "books": [
                    "AI Engineering: capítulo 5, prompting y evaluación de aplicaciones.",
                    "LLM Engineer's Handbook: capítulos de prompt engineering y evaluación.",
                    "Hands-On Large Language Models: capítulo de prompting y salidas estructuradas.",
                ],
                "all": [
                    "Curso AI Engineering, módulo de prompting.",
                    "Curso LLM Engineer, módulo 3.",
                    "Curso LLM en la práctica, módulo de aplicación.",
                ],
                "build": "Un prompt versionado con esquema Pydantic, diez casos de prueba y un informe de aciertos y fallos.",
                "done": "La salida se valida contra un esquema y puedes comparar dos versiones del prompt con métricas.",
            },
            "sources": [
                "Libros: AI Engineering (Chip Huyen), LLM Engineer's Handbook (Iusztin y Labonne), Hands-On Large Language Models.",
                "Oficial: https://platform.openai.com/docs/guides/prompt-engineering · https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview",
                "Validación: https://docs.pydantic.dev/ · https://json-schema.org/",
                "Cursos: AI Engineering, LLM Engineer y LLM en la práctica.",
            ],
            "search": "prompt ingeniería contrato few-shot salida estructurada json pydantic versionado validación",
        },
        {
            "id": "rutaaim3l3",
            "lnum": 3,
            "title": "Prompt, RAG o fine-tuning: elegir intervención",
            "minutes": 13,
            "lead": "Casi todos los problemas de un producto con LLM se pueden atacar de cuatro formas: mejorar el prompt, recuperar mejor, ajustar el modelo o cambiar el sistema que lo rodea. La decisión no se toma por moda, sino por el tipo de fallo, los datos disponibles, el coste y la latencia que puedes permitirte. Elegir mal es la forma más cara de aprender.",
            "diagram": ("matrix", {"rows": ["Prompt", "RAG", "Fine-tuning"], "cols": ["Datos", "Coste", "Control"], "mark": 1}),
            "caption": "Cada intervención cambia una palanca distinta: instrucción, evidencia o comportamiento aprendido. Ninguna sustituye a la evaluación.",
            "sections": [
                {
                    "h": "Diagnostica el fallo antes de elegir",
                    "p": [
                        "Antes de tocar nada, clasifica el error. ¿El modelo no sabe el formato? ¿Le falta información que existe en tus documentos? ¿Tiene la información pero la ignora? ¿Sigue un estilo que no es el tuyo? ¿Necesita ejecutar una acción? Cada pregunta apunta a una intervención distinta. Un fallo de formato se arregla con instrucciones y validación; un fallo de conocimiento, con retrieval; un fallo de conducta estable, con ejemplos o ajuste.",
                        "El prompt es la intervención más barata y rápida. Sirve para clarificar la tarea, cambiar el tono, imponer un formato o añadir criterios de rechazo. Su límite es que no añade conocimiento nuevo ni garantiza consistencia absoluta. Si el problema es que el modelo no conoce tus políticas, un prompt más largo solo hará que invente con más confianza.",
                        "RAG es la intervención adecuada cuando la respuesta depende de datos que cambian, son privados o exceden el contexto. Añade recuperación, citas y actualización sin reentrenar. Su límite es que depende de la calidad del índice y del retrieval: si el documento correcto no se recupera, el mejor prompt del mundo no salvará la respuesta. Mide recall antes de culpar al modelo.",
                    ],
                },
                {
                    "h": "Qué hace y qué no hace el fine-tuning",
                    "p": [
                        "El fine-tuning supervisado ajusta los pesos con ejemplos de entrada y salida. Es útil para fijar un formato muy específico, imitar un estilo, mejorar una tarea estrecha o destilar el comportamiento de un modelo grande en uno pequeño. No es una base de datos: los hechos aprendidos se mezclan con los patrones y no se pueden actualizar ni citar con fiabilidad. Para conocimiento cambiante, RAG sigue siendo mejor.",
                        "El ajuste tiene costes ocultos: construir un dataset limpio, dividir entrenamiento y validación, elegir hiperparámetros, evaluar antes y después, versionar el modelo y servir una nueva versión. Las técnicas eficientes como LoRA y QLoRA reducen el coste de entrenamiento, pero no eliminan el trabajo de datos ni el riesgo de sobreajuste. Un dataset de cien ejemplos mal etiquetados produce un modelo seguro de cosas falsas.",
                        "Antes de ajustar, agota las alternativas baratas: prompt con ejemplos, salida estructurada, retrieval, herramientas y reglas de negocio. Si después de eso el modelo sigue fallando en una tarea estable y bien definida, el ajuste puede tener sentido. Hazlo con una línea base medida y un conjunto de evaluación reservado; si no puedes demostrar la mejora, no despleges.",
                    ],
                },
                {
                    "h": "La decisión como experimento",
                    "p": [
                        "Formula la decisión como un experimento: hipótesis, cambio, métrica, coste y criterio de éxito. Por ejemplo: «si añado reranking, el recall@5 subirá del 62 % al 80 % con un incremento de latencia menor de 300 ms». Ejecuta el cambio en una rama, mide contra el mismo conjunto y decide. Así evitas discusiones de opinión y acumulas evidencia para la entrevista.",
                        "Combina intervenciones cuando sea necesario. Un sistema maduro suele usar prompt estructurado, RAG con citas, herramientas para acciones y un modelo ajustado o pequeño para una subtarea. La clave es que cada pieza tenga una razón y una métrica. Añadir complejidad sin medir es la forma más común de convertir un prototipo frágil en un sistema imposible de mantener.",
                        "El coste total incluye tokens, latencia, infraestructura, mantenimiento y riesgo. Un modelo más caro puede salir más barato si reduce reintentos y revisiones; un modelo pequeño puede ser mejor si la tarea está bien acotada. Calcula coste por tarea completada, no por token aislado, y compáralo con el valor que genera. Esa conversación es la que un hiring manager quiere oír.",
                    ],
                },
            ],
            "brief": [
                "Clasifica el fallo: formato, conocimiento, conducta o acción",
                "Prompt para intención y formato; RAG para datos cambiantes o privados",
                "Fine-tuning para conducta estable y tareas estrechas, no para almacenar hechos",
                "Decide con un experimento medido: hipótesis, cambio, métrica y coste",
            ],
            "keys": [
                "No uses fine-tuning para arreglar un problema de retrieval.",
                "RAG no compensa un índice sucio ni un chunking sin metadatos.",
                "El prompt más largo no añade conocimiento; solo cambia la probabilidad.",
                "Antes de ajustar, agota prompt, esquema, retrieval y reglas.",
                "Mide coste por tarea completada, no solo precio por millón de tokens.",
            ],
            "example": "Un equipo quiere ajustar un modelo porque el asistente inventa precios. Al analizar veinte fallos, descubre que el precio correcto está en una tabla que el retrieval no indexa porque el PDF se parseó como imagen. Añaden OCR, metadatos y un filtro por vigencia. El recall sube y las invenciones caen sin tocar el modelo. El fine-tuning habría memorizado precios antiguos.",
            "caution": "No compares un modelo ajustado contra un prompt débil. La comparación justa usa el mismo conjunto de evaluación, el mismo contexto y el mismo esfuerzo de prompting. Si no, atribuirás al fine-tuning una mejora que venía de haber escrito mejores instrucciones.",
            "route": {
                "books": [
                    "AI Engineering: capítulos 5–6, prompting, RAG y fine-tuning.",
                    "LLM Engineer's Handbook: capítulos de fine-tuning y optimización.",
                    "Hands-On Large Language Models: capítulos de ajuste y adaptación.",
                ],
                "all": [
                    "Curso AI Engineering, módulos de aplicación y adaptación.",
                    "Curso LLM Engineer, módulos de fine-tuning.",
                    "Curso LLM en la práctica, módulo de adaptación.",
                ],
                "build": "Una tabla de decisión con tres alternativas, su coste, su latencia y el experimento que las compara.",
                "done": "Puedes justificar con datos por qué eliges prompt, RAG o fine-tuning para un fallo concreto.",
            },
            "sources": [
                "Libros: AI Engineering, LLM Engineer's Handbook, Hands-On Large Language Models.",
                "Oficial: https://huggingface.co/docs/peft/ · https://platform.openai.com/docs/guides/fine-tuning",
                "Evaluación: https://docs.ragas.io/ para medir retrieval y fidelidad antes de ajustar.",
                "Cursos: AI Engineering, LLM Engineer y LLM en la práctica.",
            ],
            "search": "prompt rag fine-tuning decisión coste latencia lora peft destilación experimento",
        },
    ],
    "quiz": {
        "id": "rutaaim3q",
        "title": "Cierre del módulo 03",
        "summary": [
            "El transformer convierte tokens en representaciones contextuales y predice el siguiente token.",
            "La ventana de contexto es un presupuesto: afecta a coste, latencia y calidad de recuperación.",
            "Un prompt de producción es un contrato versionado con formato, validación y casos de prueba.",
            "Prompt, RAG y fine-tuning resuelven fallos distintos; la elección se demuestra con un experimento medido.",
        ],
        "questions": [
            {
                "q": "¿Qué hace un modelo de lenguaje en cada paso de generación?",
                "options": [
                    "Consulta una base de datos de hechos verificados",
                    "Estima una distribución sobre el siguiente token y elige uno",
                    "Ejecuta un motor de reglas sobre el prompt",
                    "Entrena de nuevo con el contexto recibido",
                ],
                "answer": 1,
                "why": "Es autorregresivo: condiciona cada token en el contexto anterior y no entrena durante la inferencia.",
            },
            {
                "q": "¿Por qué la ventana de contexto no es un almacén gratuito?",
                "options": [
                    "Porque el modelo olvida el prompt inicial",
                    "Porque cada token consume memoria, coste y atención, y la calidad decae en contextos muy largos",
                    "Porque solo admite texto en inglés",
                    "Porque el proveedor borra los documentos cada hora",
                ],
                "answer": 1,
                "why": "El contexto se paga en tokens y latencia, y la recuperación de información en posiciones intermedias puede empeorar.",
            },
            {
                "q": "¿Cuándo es más apropiado RAG que fine-tuning?",
                "options": [
                    "Cuando quieres cambiar el estilo de escritura del modelo",
                    "Cuando la respuesta depende de documentos privados o cambiantes que debes citar",
                    "Cuando quieres reducir el número de parámetros",
                    "Cuando no tienes datos de evaluación",
                ],
                "answer": 1,
                "why": "RAG aporta evidencia actualizable y citas; el fine-tuning no es una base de datos de hechos.",
            },
            {
                "q": "¿Qué hace que un prompt sea de producción?",
                "options": [
                    "Que sea largo y use mayúsculas",
                    "Que esté versionado, tenga formato validable y se pruebe con un conjunto de casos",
                    "Que lo haya escrito un modelo más grande",
                    "Que incluya la palabra «experto»",
                ],
                "answer": 1,
                "why": "La producción exige trazabilidad, validación y evaluación reproducible, no técnicas de estilo.",
            },
        ],
        "exercises": [
            "Tokeniza tres textos de tu dominio y calcula cuántos tokens ocupa el contexto que envías hoy.",
            "Convierte un prompt libre en un contrato con esquema Pydantic y diez casos de prueba.",
            "Elige un fallo real y escribe el experimento que compara prompt, RAG y fine-tuning con métricas y coste.",
        ],
        "search": "transformer contexto prompt rag fine-tuning contrato validación experimento",
    },
}
