MODULE = {
    "num": "01",
    "title": "Punto de partida",
    "sub": "Qué tienes, qué pide el mercado y qué camino elegir",
    "lessons": [
        {
            "id": "rutaaim1l1",
            "lnum": 1,
            "title": "Tu biblioteca ya es el temario",
            "minutes": 12,
            "lead": "No te falta un libro más: te falta un orden. Con dieciséis libros y diecisiete cursos ya cubres la mayor parte de la teoría que se pide en una oferta de AI engineer. El problema es que una biblioteca no es un plan de estudios, y el mercado no contrata índices: contrata evidencia de que sabes construir, medir y explicar un sistema.",
            "diagram": ("flow", ["16 libros", "17 cursos", "Diagnóstico", "Itinerario"]),
            "caption": "La biblioteca es la materia prima. El curso la convierte en diagnóstico, secuencia y evidencia.",
            "sections": [
                {
                    "h": "Lo que ya tienes",
                    "p": [
                        "Tu estantería tiene tres capas. La primera es la base de ingeniería y machine learning: Hands-On Machine Learning, The Hundred-Page Language Models Book, Build a Large Language Model y los cursos de Machine Learning y Modelos de Lenguaje. La segunda es la capa de aplicación: AI Engineering, Hands-On Large Language Models, LLM Engineer's Handbook y Building Applications with AI Agents. La tercera es la capa de operación y carrera: LLMOps, Designing Machine Learning Systems, Evals for AI Engineers, Designing Data-Intensive Applications, System Design Interview, Fundamentals of Software Architecture, The Software Engineer's Guidebook y Staff Engineer.",
                        "Esa cobertura es más que suficiente para empezar. AI Engineering y LLM Engineer's Handbook explican el ciclo completo de una aplicación con modelos; Hands-On LLM aporta práctica; Evals cubre la medición; LLMOps y Designing ML Systems cubren despliegue y operación; DDIA y System Design cubren los fundamentos distribuidos; los libros de carrera enseñan a comunicar y a crecer. Lo que no tienes es una secuencia que conecte esas piezas con un puesto de trabajo.",
                        "El error habitual es leer por prestigio: empezar por el libro más avanzado, subrayarlo entero y no construir nada. El segundo error es leer por ansiedad: acumular cursos y PDFs para sentir progreso sin enfrentarse a un problema real. Este curso evita ambos. Cada módulo te dice qué leer, qué saltar, qué construir y qué evidencia guardar.",
                    ],
                },
                {
                    "h": "Lo que pide el mercado",
                    "p": [
                        "Las ofertas de AI engineer de 2026 repiten un núcleo bastante estable: Python, construcción de aplicaciones con LLMs, RAG, agentes y herramientas, evaluación, APIs y despliegue. Los análisis de ofertas sitúan LLMs y Python en la parte alta de los requisitos, los agentes en torno al 40 % y los contenedores cerca del 18 %. No son cifras para memorizar: son una señal de dónde poner el esfuerzo.",
                        "Hay una diferencia importante entre AI engineer y ML engineer. El ML engineer entrena y sirve modelos; el AI engineer construye productos sobre modelos existentes. Eso significa que el centro de gravedad no es la teoría del descenso de gradiente, sino el diseño de retrieval, la calidad del contexto, la evaluación, el coste por tarea y la capacidad de integrar el modelo en un producto que alguien usa. Los libros de ML te dan fundamento; los de aplicación te dan el oficio.",
                        "Las empresas que ya tienen un caso de uso no buscan a alguien que sepa recitar arquitecturas. Buscan a alguien que pueda responder: ¿cómo sabes que la respuesta es buena?, ¿cuánto cuesta?, ¿qué pasa cuando el modelo falla?, ¿cómo lo despliegas?, ¿cómo evitas que un agente borre algo? Esas preguntas se responden con proyectos y métricas, no con un temario leído.",
                    ],
                },
                {
                    "h": "El diagnóstico de seis preguntas",
                    "p": [
                        "Antes de elegir itinerario, haz un diagnóstico honesto. Puntúa de 0 a 2 cada pregunta: 0 si no lo has hecho nunca, 1 si lo has hecho con ayuda o en un tutorial, 2 si puedes hacerlo desde cero y explicar las decisiones. ¿Puedes construir una API tipada con tests y desplegarla en un contenedor? ¿Puedes escribir SQL para responder una pregunta de negocio y detectar datos sucios? ¿Puedes construir un RAG con citas y medir retrieval y respuesta?",
                        "Las otras tres preguntas son: ¿puedes construir un agente con herramientas, límites y aprobación humana? ¿Puedes instrumentar una aplicación para reconstruir una mala respuesta y calcular su coste? ¿Puedes explicar un proyecto en una entrevista con problema, restricciones, alternativas, decisión, resultado y fallo? Si alguna respuesta es 0, ese es tu primer módulo. Si casi todas son 1, tu problema no es aprender más: es convertir tutoriales en proyectos propios.",
                        "El diagnóstico no sirve para etiquetarte, sino para ordenar el esfuerzo. Un perfil que ya programa y ha tocado APIs puede saltarse parte del módulo 2 y dedicar ese tiempo a evals y agentes. Un perfil que viene de datos puede invertir menos en SQL y más en APIs y despliegue. El curso está diseñado para leerse en orden, pero el diagnóstico te dice dónde puedes acelerar sin dejar huecos.",
                    ],
                },
            ],
            "brief": [
                "Ya tienes la teoría: 16 libros y 17 cursos cubren el stack de un AI engineer",
                "El mercado pide evidencia de construcción, evaluación, coste y despliegue",
                "El diagnóstico de seis preguntas convierte la ansiedad en un orden de prioridades",
                "No leas por prestigio ni por acumulación: lee para resolver una decisión",
            ],
            "keys": [
                "Tu ventaja no es tener más libros, sino conectarlos con proyectos.",
                "Distingue AI engineer (construye con modelos) de ML engineer (entrena modelos).",
                "Puntúa tus habilidades con evidencia, no con sensaciones.",
                "Elige un rol objetivo y un hueco principal antes de abrir el primer libro.",
                "Si todo está en nivel 1, tu siguiente paso es construir, no leer otro curso.",
            ],
            "example": "Una analista de datos con cinco años de experiencia quiere pasar a AI engineer. Ha hecho tres cursos de prompting y ha leído AI Engineering, pero no tiene ningún servicio desplegado. El diagnóstico le da 2 en SQL y datos, 1 en Python y APIs, 0 en RAG, agentes, evals y despliegue. Su plan no es leer otro libro de LLMs: es construir una API de RAG sobre sus datos, medirla y desplegarla. El libro que ya tiene le sirve de referencia, no de excusa.",
            "caution": "No conviertas el diagnóstico en una profecía. Un 0 significa que aún no lo has practicado, no que no puedas aprenderlo. La secuencia está pensada para empezar desde cero en varias áreas y llegar a un nivel demostrable en doce semanas.",
            "route": {
                "books": [
                    "The Software Engineer's Guidebook: capítulos de carrera y aprendizaje.",
                    "AI Engineering: capítulo 1, el nuevo stack de aplicaciones.",
                    "LLMOps: capítulo 1, qué cambia respecto a MLOps.",
                ],
                "all": [
                    "Curso AI Engineering, módulos 1–2.",
                    "Curso LLMOps, módulos 1–2.",
                    "Curso Software Engineer, módulos de carrera.",
                ],
                "build": "Una página con tu inventario, tus tres fortalezas, tus tres huecos y el rol al que apuntas.",
                "done": "Puedes nombrar el rol objetivo y los tres huecos que vas a cerrar con evidencia.",
            },
            "sources": [
                "Libros: AI Engineering (Chip Huyen), LLM Engineer's Handbook (Iusztin y Labonne), LLMOps (Abi Aryan), The Software Engineer's Guidebook (Gergely Orosz).",
                "Cursos: AI Engineering, LLMOps y Software Engineer de la biblioteca.",
                "Mercado: informes de empleo 2026 y ofertas reales de AI engineer; usa las cifras como señal, no como dogma.",
                "Documentación oficial: https://docs.python.org/3/ y https://fastapi.tiangolo.com/ para la base técnica.",
            ],
            "search": "diagnóstico biblioteca inventario AI engineer mercado rol habilidades huecos evidencia",
        },
        {
            "id": "rutaaim1l2",
            "lnum": 2,
            "title": "Dos itinerarios, un mismo destino",
            "minutes": 12,
            "lead": "El curso tiene dos entradas. El itinerario A es para quien solo tiene los libros y quiere exprimirlos sin comprar nada más. El itinerario B es para quien ya tiene los cursos y quiere usarlos como acelerador, reservando los libros para la profundidad. Ambos terminan en el mismo lugar: tres proyectos, un portfolio y una campaña de entrevistas.",
            "diagram": ("matrix", {"rows": ["Solo libros", "Todo en uno"], "cols": ["10 h/sem", "20 h/sem"], "mark": 0}),
            "caption": "No hay un itinerario superior. Hay uno que encaja con tu tiempo, tus materiales y tu urgencia por cambiar de empleo.",
            "sections": [
                {
                    "h": "Itinerario A: solo libros",
                    "p": [
                        "Si solo tienes los PDFs, no necesitas comprar nada para llegar al nivel de un AI engineer junior o mid. Necesitas leer ocho de los dieciséis libros con intención y usar los otros ocho como referencia. El núcleo es AI Engineering para el mapa, LLM Engineer's Handbook para el ciclo de vida, Hands-On LLM para la práctica, Evals para la medición, LLMOps para la operación, DDIA para los datos, System Design para la arquitectura y Software Engineer's Guidebook para la carrera.",
                        "La secuencia de doce semanas es: dos semanas de base (Python, APIs, SQL, Git, Docker), tres de núcleo LLM y prompting, tres de RAG y evals, dos de agentes, una de operación y seguridad, y una de portfolio y entrevistas. No leas los libros enteros en orden. Lee los capítulos que responden a la decisión de la semana y vuelve a ellos cuando el proyecto te obligue. Un libro leído con un problema delante se recuerda diez veces mejor.",
                        "El riesgo del itinerario A es la falta de estructura externa. Para compensarlo, usa los checkpoints de este curso: cada semana tiene un entregable pequeño y cada módulo un proyecto. Si no puedes mostrar el entregable, no has terminado la semana, aunque hayas leído cien páginas. La lectura es insumo; el artefacto es la prueba.",
                    ],
                },
                {
                    "h": "Itinerario B: todo en uno",
                    "p": [
                        "Si ya tienes los cursos, úsalos como capa de prelectura. Un curso de tres horas te da el mapa y el vocabulario; el libro te da los matices y los casos que el curso comprimió. La regla es simple: primero el curso para saber qué buscar, después el capítulo del libro para entender por qué, y al final el proyecto para comprobar si sirve. Nunca al revés, porque el libro sin mapa se convierte en una lectura pasiva.",
                        "Este itinerario ahorra tiempo pero no elimina el trabajo. Los cursos son resúmenes excelentes para repasar y para nivelar, pero no sustituyen la práctica de implementar un retrieval, medir un recall o depurar un agente. Si solo ves los cursos, tendrás la sensación de entender y te faltará la evidencia. Por eso el itinerario B reserva al menos el 50 % del tiempo a construir.",
                        "La ventaja del itinerario B es que puedes estudiar en capas: el curso en el transporte o en una pausa, el libro en una sesión profunda y el proyecto en el fin de semana. También puedes usar los cursos para preparar entrevistas: sus resúmenes y quizzes son un buen repaso de vocabulario y trade-offs. Lo que no puedes hacer es contar cursos como proyectos. El entrevistador pregunta qué construiste, no qué viste.",
                    ],
                },
                {
                    "h": "El calendario de quien trabaja",
                    "p": [
                        "Doce semanas con un empleo no son doce semanas de ocho horas diarias. Son tres noches de dos horas y un bloque de cuatro a seis horas el sábado, con una hora extra de revisión el domingo. Eso da entre diez y doce horas semanales, suficientes para un itinerario intensivo si proteges el tiempo y aceptas que algunas semanas serán imperfectas. La constancia vale más que la intensidad de la primera semana.",
                        "Reparte el tiempo en tres tercios: 30 % leer o ver el curso, 50 % construir y 20 % escribir y entrevistar. Si una semana se te va en leer, la siguiente empieza por el proyecto. Si un proyecto se atasca, reduce el alcance antes de romper el calendario. El objetivo no es terminar todos los capítulos, sino tener tres proyectos que puedas defender y una historia de aprendizaje que puedas contar.",
                        "El calendario debe incluir amortiguación. Deja la semana 6 y la semana 12 para recuperar retrasos, pulir el portfolio y hacer mock interviews. Si no necesitas la amortiguación, úsala para profundizar en el proyecto que más te interese. La fecha de cambio de empleo no se negocia con el perfeccionismo: se negocia con el alcance.",
                    ],
                },
            ],
            "brief": [
                "Itinerario A: ocho libros núcleo, el resto como referencia, 10–12 h/semana",
                "Itinerario B: cursos como prelectura, libros para profundidad, 8–10 h/semana",
                "El calendario real de quien trabaja: tres noches y un bloque de fin de semana",
                "Ambos itinerarios terminan en tres proyectos y una campaña de entrevistas",
            ],
            "keys": [
                "Elige el itinerario por tiempo y materiales, no por prestigio.",
                "No leas un libro entero si un capítulo responde a tu decisión.",
                "Los cursos aceleran el mapa; los proyectos producen la evidencia.",
                "Reserva semanas de amortiguación para no romper el plan.",
                "Si el proyecto se atasca, reduce alcance antes de reducir calidad.",
            ],
            "example": "Un desarrollador backend con dos hijos elige el itinerario B. De lunes a viernes ve un módulo de curso en el tren (30 minutos), martes y jueves construye dos horas, y el sábado hace un bloque de cinco horas. En la semana 4 ha terminado el curso de AI Engineering y ha construido una API de RAG sencilla. No ha leído el libro entero, pero puede explicar por qué eligió pgvector y cómo mide el recall. Eso es lo que llevará a la entrevista.",
            "caution": "No confundas un plan ambicioso con un plan realista. Si solo puedes dedicar seis horas semanales, elige un itinerario de 16–20 semanas; el curso sigue funcionando, pero la fecha de cambio de empleo se mueve. Es mejor un plan de 20 semanas cumplido que uno de 12 abandonado en la semana 3.",
            "route": {
                "books": [
                    "AI Engineering: capítulos 1–2.",
                    "LLM Engineer's Handbook: capítulos 1–2.",
                    "System Design Interview: capítulo de escalabilidad y estimaciones.",
                ],
                "all": [
                    "Curso AI Engineering, módulos 1–3.",
                    "Curso LLM Engineer, módulos 1–2.",
                    "Curso System Design, módulos 1–2.",
                ],
                "build": "Un calendario de 12 semanas con tres proyectos, checkpoints y dos semanas de amortiguación.",
                "done": "Tienes itinerario, horas bloqueadas, fecha de primer entregable y fecha de campaña de entrevistas.",
            },
            "sources": [
                "Libros: AI Engineering, LLM Engineer's Handbook, System Design Interview (Alex Xu).",
                "Cursos: AI Engineering, LLM Engineer, System Design y Software Engineer.",
                "Documentación oficial: https://docs.python.org/3/ y https://git-scm.com/doc para la base.",
                "Plantilla de calendario: usa una hoja de cálculo o un README con semanas, entregable y estado.",
            ],
            "search": "itinerario solo libros todo en uno calendario 90 días trabajar estudio semanas",
        },
        {
            "id": "rutaaim1l3",
            "lnum": 3,
            "title": "El contrato: leer, construir, medir, contar",
            "minutes": 11,
            "lead": "Este curso no se aprueba leyendo. Se aprueba cuando puedes mostrar un artefacto, una métrica y una decisión. El contrato es simple: cada tema termina en algo que otra persona puede ejecutar, revisar o discutir. Si no hay artefacto, no hay aprendizaje demostrable; solo hay familiaridad.",
            "diagram": ("loop", ["Leer", "Construir", "Medir", "Contar"]),
            "caption": "El ciclo se repite en cada lección y en cada proyecto. La salida de una vuelta es la entrada de la siguiente.",
            "sections": [
                {
                    "h": "Leer con una pregunta",
                    "p": [
                        "Antes de abrir un capítulo, escribe la decisión que esperas tomar con él. Por ejemplo: «¿debo usar RAG o fine-tuning para este caso?», «¿qué métrica me dice si el retrieval mejoró?», «¿cómo despliego esto sin que se caiga?». Esa pregunta cambia la forma de leer: buscas criterios, no definiciones. Al terminar, escribe cinco bullets con lo que cambió en tu decisión y un contraejemplo que el autor no cubre.",
                        "No subrayes pasivamente. Anota solo lo que puedas usar en una frase propia: una regla, un trade-off, un número, una advertencia. Si no puedes explicarlo sin el libro delante, no lo has entendido. El objetivo no es tener un resumen bonito, sino poder defender una decisión en una entrevista o en una revisión de código.",
                        "Usa los cursos como mapa y los libros como profundidad. Un curso te dice qué existe; un capítulo te dice por qué existe y cuándo falla. Si el curso y el libro se contradicen, gana la documentación oficial de la tecnología concreta y, por encima de todo, tu experimento. La jerarquía es: tu medición, la documentación oficial, el libro, el curso, el blog.",
                    ],
                },
                {
                    "h": "Construir para demostrar",
                    "p": [
                        "Cada módulo tiene un entregable. No es un ejercicio de clase: es una pieza pequeña de portfolio. El módulo 2 termina en una API con tests y Docker; el 3, en una comparación de modelos con coste y latencia; el 4, en un RAG con citas y evals; el 5, en un agente con herramientas y guardrails; el 6, en un sistema instrumentado y evaluado; el 7, en tres proyectos y una campaña de entrevistas.",
                        "Un entregable mínimo tiene cinco partes: repositorio ejecutable, README con problema y decisiones, demo o endpoint, métricas antes/después y una nota de fallo. Esa nota es la más valiosa: explica qué no funcionó, qué probaste y qué aprendiste. Los entrevistadores recuerdan más una historia de fallo bien contada que una lista de tecnologías.",
                        "No esperes a tener un proyecto perfecto. Publica una versión pequeña, úsala, mide y mejora. Un RAG sobre cincuenta documentos con veinte preguntas y un eval honesto vale más que un sistema enorme que nunca se ejecutó. La profundidad se demuestra con decisiones, no con líneas de código.",
                    ],
                },
                {
                    "h": "Medir y contar",
                    "p": [
                        "Define la métrica antes de construir. Si el proyecto es RAG, mide recall@5, fidelidad de la respuesta y tasa de citas correctas. Si es un agente, mide éxito de la tarea, pasos, coste y acciones inseguras. Si es rendimiento, mide p50, p95, tokens por segundo y coste por mil peticiones. Sin línea base no hay mejora; solo hay opinión.",
                        "Lleva una bitácora semanal: qué leíste, qué construiste, qué mediste, qué falló y qué harás después. Al final del curso, esa bitácora se convierte en el guion de tus entrevistas y en la sección «decisiones» de tus README. No es burocracia: es la materia prima de tu narrativa profesional.",
                        "Contar bien es parte del trabajo. Usa una estructura estable: problema, restricciones, alternativas, decisión, resultado y siguiente paso. Cuantifica cuando puedas y sé honesto cuando no. «No medí esto» es una respuesta válida si explicas por qué y qué harías para medirlo. La credibilidad se construye con límites reconocidos, no con certezas inventadas.",
                    ],
                },
            ],
            "brief": [
                "Lee con una decisión delante y escribe un contraejemplo",
                "Cada módulo produce un artefacto ejecutable, no un resumen",
                "Mide antes/después con una métrica ligada a la decisión",
                "La bitácora y la nota de fallo son el guion de la entrevista",
            ],
            "keys": [
                "Si no puedes explicarlo sin el libro, no lo has aprendido.",
                "Jerarquía de verdad: tu medición, documentación oficial, libro, curso, blog.",
                "Todo entregable necesita README, demo, métrica y nota de fallo.",
                "Publica pequeño y mejora; no esperes al proyecto perfecto.",
                "Cuenta las decisiones con problema, restricciones, alternativas y resultado.",
            ],
            "example": "Un estudiante construye un RAG sobre las políticas de su empresa. La primera versión responde bien en diez preguntas fáciles. En lugar de celebrarlo, escribe veinte casos difíciles, mide recall@5 y descubre que falla en preguntas con fechas. Añade metadatos y filtros por fecha. El recall sube, pero la latencia también. Documenta el trade-off y lo lleva a la entrevista. Esa historia vale más que decir «hice un RAG».",
            "caution": "No conviertas la métrica en el objetivo. Un recall alto con respuestas inútiles no es un buen sistema. Mide la calidad de la tarea completa, no solo la parte que te resulta fácil de instrumentar.",
            "route": {
                "books": [
                    "Evals for AI Engineers: introducción y diseño de evaluaciones.",
                    "Staff Engineer: capítulos de impacto y escritura.",
                    "The Software Engineer's Guidebook: capítulos de aprendizaje y carrera.",
                ],
                "all": [
                    "Curso Evals, módulo 1.",
                    "Curso Staff Engineer, módulos 1–2.",
                    "Curso Software Engineer, módulos de método.",
                ],
                "build": "Una plantilla de bitácora con decisión, fuentes, métrica, resultado y siguiente paso.",
                "done": "Has registrado una decisión con su métrica, un contraejemplo y una nota de fallo.",
            },
            "sources": [
                "Libros: Evals for AI Engineers (Shankar y Husain), Staff Engineer (Will Larson), The Software Engineer's Guidebook (Gergely Orosz).",
                "Cursos: Evals, Staff Engineer y Software Engineer.",
                "Documentación oficial: https://docs.pytest.org/ para convertir criterios en pruebas reproducibles.",
                "Plantilla: problema, restricciones, alternativas, decisión, resultado, fallo y siguiente paso.",
            ],
            "search": "leer construir medir contar bitácora evidencia portfolio aprendizaje contraejemplo",
        },
    ],
    "quiz": {
        "id": "rutaaim1q",
        "title": "Cierre del módulo 01",
        "summary": [
            "Tu biblioteca cubre la teoría; el curso la convierte en secuencia, práctica y evidencia.",
            "El mercado pide Python, LLMs, RAG, agentes, evals, APIs y despliegue, demostrados con proyectos.",
            "Puedes elegir entre el itinerario solo libros y el todo en uno; ambos terminan en tres proyectos.",
            "Cada lección produce un artefacto con métrica, README y nota de fallo.",
        ],
        "questions": [
            {
                "q": "¿Cuál es el principal problema que resuelve este curso?",
                "options": [
                    "Falta de libros sobre modelos de lenguaje",
                    "Falta de orden y evidencia para convertir la biblioteca en empleo",
                    "Falta de acceso a modelos propietarios",
                    "Falta de teoría sobre transformers",
                ],
                "answer": 1,
                "why": "Ya hay material de sobra; lo que falta es una secuencia con entregables, métricas y narrativa de entrevista.",
            },
            {
                "q": "¿Qué diferencia central hay entre AI engineer y ML engineer?",
                "options": [
                    "El AI engineer entrena modelos desde cero y el ML engineer los usa",
                    "El AI engineer construye productos sobre modelos existentes; el ML engineer entrena y sirve modelos",
                    "El AI engineer no necesita Python",
                    "El ML engineer solo trabaja con imágenes",
                ],
                "answer": 1,
                "why": "El AI engineer se centra en retrieval, prompts, agentes, evals y producto; el ML engineer en datos, entrenamiento y serving del modelo.",
            },
            {
                "q": "¿Qué debe incluir un entregable mínimo de portfolio?",
                "options": [
                    "Solo el código, sin documentación",
                    "Un repositorio ejecutable, README, demo, métricas y nota de fallo",
                    "Una lista de cursos completados",
                    "Un benchmark público sin datos propios",
                ],
                "answer": 1,
                "why": "La evidencia combina ejecución, decisiones documentadas, resultados medidos y aprendizaje de los fallos.",
            },
            {
                "q": "¿Cuál es la jerarquía de verdad recomendada cuando hay contradicciones?",
                "options": [
                    "Blog, curso, libro, documentación oficial",
                    "Tu medición, documentación oficial, libro, curso, blog",
                    "El libro siempre, porque es más largo",
                    "La opinión del entrevistador",
                ],
                "answer": 1,
                "why": "Tu experimento y la documentación oficial son la referencia; los libros y cursos ayudan a interpretar, pero no sustituyen la evidencia.",
            },
        ],
        "exercises": [
            "Puntúa de 0 a 2 las seis preguntas de diagnóstico y escribe el hueco que atacarás primero.",
            "Elige tu itinerario y bloquea en un calendario real las horas de las próximas cuatro semanas.",
            "Escribe una bitácora de una página con una decisión reciente, su métrica y un contraejemplo.",
        ],
        "search": "diagnóstico itinerario evidencia portfolio bitácora mercado AI engineer",
    },
}
