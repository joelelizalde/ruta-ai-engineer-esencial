MODULE = {
    "num": "05",
    "title": "Agentes y herramientas",
    "sub": "Dar capacidad de acción sin regalar el control",
    "lessons": [
        {
            "id": "rutaaim5l1",
            "lnum": 1,
            "title": "Tool calling y MCP",
            "minutes": 13,
            "lead": "Un agente empieza cuando el modelo deja de solo escribir y empieza a pedir acciones: buscar, calcular, consultar una base de datos, enviar un correo. Tool calling es el mecanismo que permite esa conversación entre modelo y código. MCP es un protocolo para estandarizar cómo se exponen esas herramientas. La clave no es que el modelo «pueda hacer de todo», sino que cada acción tenga contrato, permisos y consecuencias controladas.",
            "diagram": ("flow", ["Objetivo", "Plan", "Herramienta", "Observación", "Respuesta"]),
            "caption": "El modelo propone una llamada; tu código valida, ejecuta y devuelve el resultado. El modelo nunca ejecuta directamente.",
            "sections": [
                {
                    "h": "Cómo funciona una llamada a herramienta",
                    "p": [
                        "El desarrollador declara un conjunto de herramientas con nombre, descripción y esquema de parámetros. El modelo recibe esa lista y, ante una petición, puede devolver una llamada estructurada en lugar de texto. Tu código valida los argumentos, ejecuta la función real y devuelve el resultado al modelo, que continúa razonando. La ejecución siempre ocurre en tu infraestructura, bajo tus reglas.",
                        "La descripción de la herramienta es parte del prompt. Un nombre claro, una descripción precisa y un esquema estricto reducen errores. «Busca información» es ambiguo; «busca_clientes(query: str, limite: int) devuelve clientes cuyo nombre contiene query» es accionable. Documenta qué hace, qué devuelve, qué errores puede lanzar y cuándo no debe usarse. El modelo elige entre opciones con esa información.",
                        "Valida los argumentos con el mismo rigor que una API pública. Un agente que puede consultar cualquier tabla o ejecutar cualquier comando es una brecha de seguridad esperando a ocurrir. Define límites, listas de permitidos, presupuestos y timeouts. Si la herramienta escribe, exige idempotencia y confirmación. El modelo propone; el sistema dispone.",
                    ],
                },
                {
                    "h": "MCP y el ecosistema de herramientas",
                    "p": [
                        "Model Context Protocol (MCP) es un estándar abierto para conectar aplicaciones con servidores que exponen herramientas, recursos y prompts. En lugar de integrar cada herramienta a mano en cada cliente, el servidor describe sus capacidades y el cliente las descubre. Eso facilita reutilizar integraciones entre asistentes, IDE y agentes, y reduce el código específico de cada proveedor.",
                        "MCP no elimina los problemas de seguridad: los mueve. Un servidor MCP puede acceder a archivos, bases de datos o APIs; si no limita permisos, el agente hereda ese acceso. Aplica el principio de mínimo privilegio, ejecuta servidores en entornos aislados, revisa qué recursos expone y registra cada llamada. La comodidad de descubrir herramientas no debe convertirse en una puerta abierta.",
                        "No todo necesita MCP. Para un proyecto pequeño, una función local bien tipada es más simple y fácil de auditar. MCP aporta cuando quieres interoperabilidad entre clientes o cuando varias aplicaciones deben compartir las mismas herramientas. Elige por necesidad operativa, no porque sea la novedad del mes.",
                    ],
                },
                {
                    "h": "Errores, reintentos y selección",
                    "p": [
                        "Las herramientas fallan: la API devuelve 500, la base tarda, el argumento es inválido, el resultado es vacío. El agente debe recibir errores claros y tener una política: reintentar con backoff, probar otra herramienta, pedir aclaración o detenerse. Un error silencioso que se convierte en una respuesta plausible es peor que un fallo visible. Devuelve mensajes estructurados y limita el número de reintentos.",
                        "La selección de herramientas también se degrada con el número. Con tres opciones el modelo elige bien; con treinta, aumenta la confusión y el coste del prompt. Agrupa herramientas por dominio, usa nombres distintos y considera un enrutador que reduzca el conjunto según la tarea. Mide la tasa de llamadas correctas y la de llamadas innecesarias.",
                        "El bucle del agente necesita un límite de pasos, un presupuesto de tokens y una condición de parada. Sin ellos, un agente puede iterar indefinidamente o gastar dinero intentando resolver un problema mal planteado. La parada puede ser éxito, error irrecuperable, presupuesto agotado o necesidad de intervención humana. Diseña esas salidas antes de la demo.",
                    ],
                },
            ],
            "brief": [
                "El modelo propone llamadas estructuradas; tu código valida, ejecuta y responde",
                "La descripción y el esquema de la herramienta son parte del prompt y determinan la elección",
                "MCP estandariza el descubrimiento de herramientas, pero no sustituye permisos ni auditoría",
                "Todo bucle necesita límite de pasos, presupuesto, timeouts y condición de parada",
            ],
            "keys": [
                "El modelo nunca ejecuta: propone; la ejecución vive en tu código.",
                "Una herramienta con acceso amplio es una brecha, no una funcionalidad.",
                "Valida argumentos, limita reintentos y devuelve errores estructurados.",
                "Demasiadas herramientas degradan la selección; enruta o agrupa.",
                "Sin límite de pasos y presupuesto, el agente puede gastar sin fin.",
            ],
            "example": "Un agente de soporte consulta pedidos y emite reembolsos. En la demo, todo funciona. En producción, un usuario pide «reembolsa lo que consideres». El agente llama a la herramienta con el importe total. El equipo añade un límite de 50 €, una aprobación humana por encima y una lista de motivos válidos. El agente sigue siendo útil, pero ya no puede vaciar la caja.",
            "caution": "No confundas una llamada a herramienta con una acción segura. El modelo puede encadenar llamadas válidas que, juntas, producen un efecto indeseado. Revisa la secuencia completa y no solo cada paso.",
            "route": {
                "books": [
                    "Building Applications with AI Agents: capítulos de herramientas y acciones.",
                    "AI Engineering: capítulo de agentes y uso de herramientas.",
                    "LLM Engineer's Handbook: capítulos de agentes y despliegue.",
                ],
                "all": [
                    "Curso Agentes de IA, módulos 1–2.",
                    "Curso AI Engineering, módulo de agentes.",
                    "Curso LLM Engineer, módulo de agentes.",
                ],
                "build": "Un agente con dos herramientas tipadas, validación, límite de pasos y un test de argumento inválido.",
                "done": "Puedes mostrar una llamada correcta, un error controlado y el registro de ambos.",
            },
            "sources": [
                "Libros: Building Applications with AI Agents (Michael Albada), AI Engineering, LLM Engineer's Handbook.",
                "Oficial: https://modelcontextprotocol.io/ · https://platform.openai.com/docs/guides/function-calling",
                "Validación: https://docs.pydantic.dev/",
                "Cursos: Agentes de IA, AI Engineering y LLM Engineer.",
            ],
            "search": "tool calling function calling mcp agente herramientas esquema validación permisos",
        },
        {
            "id": "rutaaim5l2",
            "lnum": 2,
            "title": "Workflow, agente y multiagente",
            "minutes": 13,
            "lead": "La palabra «agente» se usa para todo, y eso oscurece una decisión de arquitectura importante: ¿necesitas que el modelo decida el camino o basta con una secuencia fija? Un workflow determinista es más barato, más fácil de probar y más seguro. Un agente aporta flexibilidad cuando el camino no se puede predecir. El multiagente solo se justifica cuando la separación resuelve un problema real.",
            "diagram": ("matrix", {"rows": ["Workflow", "Agente", "Multiagente"], "cols": ["Determinismo", "Coste", "Depuración"], "mark": 0}),
            "caption": "A medida que delegas decisiones al modelo, ganas flexibilidad y pierdes determinismo, previsibilidad de coste y facilidad de depuración.",
            "sections": [
                {
                    "h": "Workflow primero",
                    "p": [
                        "Un workflow es una secuencia de pasos que tú controlas: recibir, clasificar, recuperar, generar, validar, responder. El modelo puede participar en algunos pasos, pero no decide la estructura. Es fácil de medir, de reintentar y de explicar. Para la mayoría de productos con LLM —clasificación, extracción, resumen, RAG— un workflow es suficiente y superior a un agente.",
                        "Los workflows se representan bien como máquinas de estado o grafos. Cada nodo tiene una entrada, una salida y un criterio de transición. Los errores se localizan en el nodo que falla. Puedes añadir un paso de validación, un fallback o una revisión humana sin reescribir todo. Esta estructura es la que un equipo puede operar a las tres de la mañana.",
                        "La trampa es llamar «agente» a un workflow para que suene más avanzado. Si el modelo no decide nada, no es un agente. Nombrar bien importa porque cambia las expectativas de coste, latencia y riesgo. Un entrevistador experimentado detecta rápido la diferencia entre «orquesté tres pasos» y «construí un sistema que planifica».",
                    ],
                },
                {
                    "h": "Cuándo un agente aporta",
                    "p": [
                        "Un agente tiene sentido cuando el número y el orden de los pasos dependen del resultado de cada paso. Por ejemplo, investigar una incidencia: buscar, leer, correlacionar, probar una hipótesis y decidir el siguiente experimento. No puedes predefinir el camino porque depende de lo que encuentres. Ahí la flexibilidad paga el coste de la incertidumbre.",
                        "El agente necesita estado: qué objetivo tiene, qué ha intentado, qué ha observado y qué le queda. Ese estado puede vivir en el contexto, en una base de datos o en un grafo. La memoria a corto plazo conserva la conversación; la memoria a largo plazo guarda preferencias o aprendizajes. Diseña qué se guarda, durante cuánto tiempo y con qué permisos, porque la memoria también es un riesgo de privacidad.",
                        "La planificación puede ser explícita o reactiva. Un agente planificador genera una lista de pasos antes de actuar; uno reactivo decide el siguiente paso tras cada observación. Los planes explícitos son más fáciles de revisar, pero se rompen cuando el entorno cambia. Los reactivos son más flexibles, pero pueden divagar. Muchos sistemas combinan un plan inicial con replanificación tras cada resultado.",
                    ],
                },
                {
                    "h": "Multiagente sin mitos",
                    "p": [
                        "Un sistema multiagente divide una tarea entre varios agentes especializados que colaboran o se transfieren el control. Puede ser útil cuando hay dominios realmente separados, herramientas distintas o equipos que necesitan interfaces claras. Pero añade latencia, coste, coordinación y modos de fallo. Dos agentes que se pasan la pelota pueden producir un bucle más caro que un solo agente confundido.",
                        "Antes de adoptar multiagente, intenta resolver el problema con un workflow, un agente con herramientas o una división de tareas en código. Si necesitas varios agentes, define un protocolo: quién decide, qué información se comparte, cómo se resuelven los conflictos y cuándo se detiene la conversación. Un supervisor con criterios claros suele ser más robusto que una conversación libre entre pares.",
                        "La evaluación de un sistema multiagente es más difícil porque el fallo puede estar en la coordinación. Registra las transferencias, los mensajes y el coste por agente. Mide el éxito de la tarea completa, no solo la calidad de cada respuesta parcial. Y pregúntate si la complejidad se traduce en una mejora medible para el usuario; si no, simplifica.",
                    ],
                },
            ],
            "brief": [
                "Un workflow determinista es más barato, testeable y seguro para la mayoría de tareas",
                "Un agente aporta cuando el camino depende de observaciones imprevisibles",
                "Estado, memoria y planificación deben diseñarse con permisos y caducidad",
                "Multiagente solo si la separación resuelve un problema medible, no por estética",
            ],
            "keys": [
                "Empieza por el workflow más simple que resuelva la tarea.",
                "Llama agente solo a lo que decide pasos; no infles el vocabulario.",
                "La memoria es un dato sensible: define qué guardas y cuándo lo borras.",
                "Un bucle necesita plan, límite y criterio de parada.",
                "Multiagente añade coordinación; exige una métrica que justifique el coste.",
            ],
            "example": "Un equipo construye un «equipo de agentes» para responder preguntas internas: investigador, redactor y revisor. La latencia es de 40 segundos y el coste se triplica. Al medir, descubren que un workflow de retrieval + redacción + validación responde en 6 segundos con la misma calidad. Eliminan dos agentes y mejoran el producto. La lección no es «no uses agentes», sino «mide antes de añadir».",
            "caution": "No uses multiagente para compensar un prompt mal definido o un retrieval deficiente. Varios agentes compartiendo el mismo contexto malo producen errores más caros, no mejores respuestas.",
            "route": {
                "books": [
                    "Building Applications with AI Agents: capítulos de arquitectura y patrones.",
                    "AI Engineering: capítulo de agentes.",
                    "Fundamentals of Software Architecture: características y trade-offs.",
                ],
                "all": [
                    "Curso Agentes de IA, módulos 2–3.",
                    "Curso AI Engineering, módulo de agentes.",
                    "Curso Fundamentos de Arquitectura, módulos de decisiones.",
                ],
                "build": "Dos versiones de la misma tarea: un workflow fijo y un agente; compara éxito, latencia y coste.",
                "done": "Puedes defender con datos por qué eliges workflow o agente para tu caso.",
            },
            "sources": [
                "Libros: Building Applications with AI Agents, AI Engineering, Fundamentals of Software Architecture.",
                "Oficial: https://modelcontextprotocol.io/ · https://platform.openai.com/docs/guides/agents",
                "Patrones: https://martinfowler.com/articles/patterns-of-distributed-systems/ (para estado y coordinación).",
                "Cursos: Agentes de IA, AI Engineering y Fundamentos de Arquitectura.",
            ],
            "search": "agente workflow multiagente orquestación memoria planificación estado supervisor",
        },
        {
            "id": "rutaaim5l3",
            "lnum": 3,
            "title": "Guardrails, permisos y human-in-the-loop",
            "minutes": 13,
            "lead": "Dar herramientas a un modelo es darle capacidad de acción, y toda acción tiene consecuencias. Los guardrails no son un filtro moral añadido al final: son capas de control en la entrada, en la decisión, en la ejecución y en la salida. La pregunta correcta no es «¿cómo evito que el modelo haga algo malo?», sino «¿qué puede hacer, con qué límites y quién responde cuando falla?».",
            "diagram": ("stack", ["Política", "Validación de entrada", "Permisos de herramienta", "Aprobación humana", "Auditoría"]),
            "caption": "Cada capa reduce un riesgo distinto. Ninguna es suficiente sola; juntas forman un sistema defendible.",
            "sections": [
                {
                    "h": "Política antes que filtro",
                    "p": [
                        "Empieza por escribir qué puede y qué no puede hacer el sistema. ¿Puede leer datos de clientes? ¿Puede escribir en producción? ¿Puede enviar correos? ¿Qué información no debe salir nunca? Esa política se traduce en permisos concretos, no en una lista de palabras prohibidas. Un guardrail sin política es una colección de parches que se contradicen.",
                        "La validación de entrada detecta tamaño excesivo, formato inválido, contenido malicioso evidente y campos obligatorios. No pretende ser perfecta: reduce superficie y da errores claros. La validación de salida comprueba el esquema, los valores permitidos, la presencia de datos sensibles y la coherencia con la política. Si la salida no cumple, no se muestra: se rechaza, se reintenta o se escala.",
                        "Los filtros de contenido tienen falsos positivos y falsos negativos. Un filtro demasiado agresivo bloquea preguntas legítimas; uno demasiado laxo deja pasar abusos. Mide ambos tipos de error y ajusta con casos reales. Y no confíes solo en el filtro: combina reglas deterministas, clasificadores y revisión humana para los casos de alto riesgo.",
                    ],
                },
                {
                    "h": "Mínimo privilegio y acciones irreversibles",
                    "p": [
                        "Cada herramienta debe tener el permiso mínimo necesario. Si el agente solo necesita leer pedidos, no le des permiso de escritura. Si necesita escribir, limita a las tablas y columnas imprescindibles. Usa credenciales separadas por herramienta, no una cuenta de administrador compartida. Un error del modelo no debería poder borrar una base de datos.",
                        "Las acciones irreversibles —enviar un pago, borrar un registro, publicar un mensaje— requieren una capa adicional: confirmación explícita, aprobación humana o un modo de simulación. La aprobación debe mostrar al humano qué se va a hacer, con qué datos y con qué consecuencias. Un botón «aprobar» sin contexto es teatro, no control.",
                        "La idempotencia protege frente a reintentos. Si el agente repite una llamada porque no recibió respuesta, no debería duplicar el pago. Usa claves de idempotencia, estados de operación y límites de frecuencia. Estas decisiones se parecen más a ingeniería de backend que a inteligencia artificial, y por eso marcan la diferencia entre un demo y un sistema.",
                    ],
                },
                {
                    "h": "Auditoría y respuesta a incidentes",
                    "p": [
                        "Registra cada decisión relevante: quién pidió qué, qué contexto se usó, qué herramienta se llamó, con qué argumentos, qué devolvió y qué se respondió. Ese registro permite reconstruir un incidente, demostrar cumplimiento y mejorar el sistema. Si no puedes responder «¿por qué el agente hizo esto?», no tienes observabilidad; tienes una caja negra.",
                        "Define qué ocurre cuando un guardrail se dispara. ¿Se bloquea la respuesta, se degrada a un mensaje seguro, se escala a una persona, se desactiva la herramienta? Ten un interruptor de emergencia para detener acciones y un procedimiento para revisar los casos. La respuesta a incidentes es parte del producto, no un anexo legal.",
                        "La seguridad es un proceso continuo. Revisa permisos, prueba ataques de inyección, rota credenciales, actualiza dependencias y audita el acceso a datos. Los marcos como OWASP LLM Top 10 y NIST AI RMF ofrecen un mapa de riesgos; úsalos para priorizar, no para decorar el README. Un sistema seguro es el que ha pensado en el fallo antes de que ocurra.",
                    ],
                },
            ],
            "brief": [
                "Escribe la política antes de los filtros y tradúcela en permisos concretos",
                "Valida entrada y salida; rechaza o escala cuando no se cumple el contrato",
                "Mínimo privilegio, idempotencia y aprobación humana para acciones irreversibles",
                "Registra decisiones y ten un procedimiento de incidentes y un interruptor de parada",
            ],
            "keys": [
                "Un guardrail sin política es un parche, no un control.",
                "Ninguna herramienta debe tener más permisos de los que necesita.",
                "Toda acción irreversible exige confirmación contextualizada.",
                "Sin registro de decisiones no puedes auditar ni mejorar.",
                "La seguridad se prueba con ataques y se revisa con el tiempo.",
            ],
            "example": "Un agente de operaciones puede reiniciar servicios. Un día reinicia el servicio equivocado porque el nombre se parecía. El equipo añade una lista de servicios permitidos, una confirmación con el nombre exacto y un registro de quién aprobó. El agente sigue ahorrando tiempo, pero ya no puede tumbar producción por una alucinación de nombre.",
            "caution": "No pongas la seguridad solo en el prompt. «No hagas daño» no es un control técnico. Los permisos, la validación y la aprobación humana son los que limitan el daño real.",
            "route": {
                "books": [
                    "Building Applications with AI Agents: capítulos de seguridad y control.",
                    "LLMOps: capítulos de seguridad y gobierno.",
                    "Evals for AI Engineers: evaluación de seguridad y regresiones.",
                ],
                "all": [
                    "Curso Agentes de IA, módulo de seguridad.",
                    "Curso LLMOps, módulo de gobierno.",
                    "Curso Evaluación de Sistemas de IA, módulo de seguridad.",
                ],
                "build": "Un agente con lista de herramientas permitidas, límite de importe, aprobación humana y registro de auditoría.",
                "done": "Puedes demostrar un intento de acción no permitida que se bloquea y queda registrado.",
            },
            "sources": [
                "Libros: Building Applications with AI Agents, LLMOps (Abi Aryan), Evals for AI Engineers.",
                "Oficial: https://owasp.org/www-project-top-10-for-large-language-model-applications/ · https://www.nist.gov/itl/ai-risk-management-framework",
                "MCP seguridad: https://modelcontextprotocol.io/",
                "Cursos: Agentes de IA, LLMOps y Evaluación de Sistemas de IA.",
            ],
            "search": "guardrails permisos human-in-the-loop seguridad agente auditoría idempotencia owasp",
        },
    ],
    "quiz": {
        "id": "rutaaim5q",
        "title": "Cierre del módulo 05",
        "summary": [
            "Tool calling permite que el modelo proponga acciones; el código valida, ejecuta y devuelve resultados.",
            "MCP estandariza el descubrimiento de herramientas, pero no reemplaza permisos ni auditoría.",
            "Un workflow determinista suele ser mejor que un agente hasta que la tarea exige decidir el camino.",
            "Los guardrails combinan política, validación, mínimo privilegio, aprobación humana y auditoría.",
        ],
        "questions": [
            {
                "q": "¿Quién ejecuta una herramienta solicitada por el modelo?",
                "options": [
                    "El modelo, dentro de su ventana de contexto",
                    "Tu código, tras validar los argumentos y aplicar permisos",
                    "El proveedor de embeddings",
                    "El usuario, siempre manualmente",
                ],
                "answer": 1,
                "why": "El modelo solo propone la llamada; la ejecución real ocurre en tu infraestructura y bajo tus controles.",
            },
            {
                "q": "¿Cuándo es preferible un workflow a un agente?",
                "options": [
                    "Cuando el camino de pasos es conocido y se puede predefinir",
                    "Cuando quieres impresionar en una demo",
                    "Cuando no tienes tests",
                    "Cuando el coste no importa",
                ],
                "answer": 0,
                "why": "Si los pasos son predecibles, un workflow es más barato, determinista y fácil de depurar.",
            },
            {
                "q": "¿Qué principio debe regir los permisos de una herramienta?",
                "options": [
                    "Dar acceso de administrador para evitar errores",
                    "Mínimo privilegio: solo lo necesario para la tarea",
                    "Compartir una única credencial para todo el sistema",
                    "Permitir escritura para que el agente aprenda",
                ],
                "answer": 1,
                "why": "El mínimo privilegio limita el daño de un error o de una inyección; una credencial amplia multiplica el riesgo.",
            },
            {
                "q": "¿Qué hace falta antes de permitir una acción irreversible?",
                "options": [
                    "Nada, si el modelo tiene buena reputación",
                    "Confirmación contextualizada, aprobación humana o simulación",
                    "Aumentar la temperatura",
                    "Desactivar los logs para proteger la privacidad",
                ],
                "answer": 1,
                "why": "Las acciones irreversibles necesitan una capa de control que muestre consecuencias y permita detenerlas.",
            },
        ],
        "exercises": [
            "Implementa una herramienta tipada con validación y un test de argumento inválido.",
            "Construye la misma tarea como workflow y como agente; compara latencia, coste y éxito.",
            "Añade a un agente una lista de permisos, un límite de importe y un registro de auditoría.",
        ],
        "search": "tool calling mcp agente workflow guardrails permisos auditoría human-in-the-loop",
    },
}
