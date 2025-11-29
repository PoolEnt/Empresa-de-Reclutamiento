from django.db import models

# Create your models here.


#06/09 NO ME RESULTO INCORPORAR TODAS LAS IMEGESN DONDE CORRESPONDEN
#10/09 3:06am SOLUCIONADO PERO SIN PODER MODIFICARLAS

personal=[
    {'nombre':'Juan Perez', 'cargo':'Gerente', 'descripcion':'''Profesional con más de 15 años de experiencia en recursos humanos 
                                                                y gestión empresarial. Graduado de la Universidad de Chile con un MBA en Gestión de Personas, 
                                                                ha liderado equipos multidisciplinarios en diversas industrias. Su visión estratégica y 
                                                                habilidades de liderazgo han sido fundamentales para el crecimiento de Pick Me. 
                                                                Se especializa en desarrollo organizacional y transformación digital en RRHH.''',
                                                                'imagen':'gerente.png'
                                                                },
    {'nombre':'Rosa Espinoza', 'cargo':'Jefa Marketing', 'descripcion':'''Egresada de la UDD lidera la estrategia comercial y comunicacional de la empresa, impulsando el posicionamiento de marca.
                                                                            Coordina campañas publicitarias, estudios de mercado y acciones digitales para maximizar el impacto.
                                                                            Gestiona equipos creativos y colabora con otras áreas para alinear objetivos comerciales.
                                                                            Analiza métricas clave para optimizar resultados y tomar decisiones basadas en datos.
                                                                            Promueve la innovación, el crecimiento sostenible y la conexión auténtica con los clientes.''',
                                                                            'imagen':'jefaMarketing.png'
                                                                            },
    {'nombre':'Esteban Quito', 'cargo':'Asistente Gerente', 'descripcion':'''Apoya la gestión operativa y administrativa, facilitando la toma de decisiones estratégicas.
                                                                            Organiza agendas, coordina reuniones y supervisa el cumplimiento de tareas clave.
                                                                            Actúa como nexo entre el gerente y los distintos equipos, asegurando una comunicación fluida.
                                                                            Realiza informes, controla documentación y colabora en el seguimiento de proyectos.
                                                                            Su rol es esencial para mantener la eficiencia, el orden y la visión ejecutiva del área.''',
                                                                            'imagen':'asistenteGerente.png'
                                                                            },
    {'nombre':'Pedro Pedrasa', 'cargo':'Reclutador', 'descripcion':'''Identifica, atrae y selecciona talentos alineados con la cultura y objetivos de la empresa.
                                                                        Diseña estrategias de búsqueda, publica ofertas y gestiona entrevistas con enfoque humano y estratégico.
                                                                        Colabora con líderes de área para definir perfiles y necesidades específicas de cada puesto.
                                                                        Analiza métricas de contratación y mejora continua del proceso de selección.
                                                                        Su rol es clave para construir equipos sólidos, diversos y comprometidos con el crecimiento organizacional.
                                                                        ''',
                                                                        'imagen':'reclutador.png'
                                                                        },
    {'nombre':'Sofia Anderson', 'cargo':'Jefa RRHH', 'descripcion':''' Lidera la gestión del talento, promoviendo una cultura organizacional sólida y empática.
                                                                        Diseña políticas laborales, planes de desarrollo y estrategias de retención alineadas con los valores de la empresa.
                                                                        Supervisa procesos de selección, capacitación, evaluación y bienestar del equipo.
                                                                        Actúa como mediadora en conflictos y garantiza el cumplimiento normativo en materia laboral.
                                                                        Su rol es clave para construir un entorno laboral justo, motivador y orientado al crecimiento humano y profesional.''',
                                                                        'imagen':'jefaRRHH.png'
                                                                        },
]

clientes=[
    {'nombre':'Rogelio Rojas', 'profesion':'Electricista', 'resena':'El equipo de Pick Me demostró una comprensión profunda de nuestras necesidades tecnológicas y culturales. Su proceso de selección fue meticuloso y encontraron a los candidatos perfectos en un tiempo récord. Estamos extremadamente satisfechos con los resultados y continuaremos trabajando con ellos.','imagen':'rogelio.png'},
    {'nombre':'Sandra Sanders', 'profesion':'Asistente Social', 'resena':'Nos enfrentábamos a un gran desafío para encontrar personal especializado en logística. Pick Me nos proporcionó un servicio excepcional, desde el análisis de perfiles hasta las entrevistas finales. Gracias a su apoyo, hemos logrado optimizar nuestra operación de manera significativa.','imagen':'sandra.png'},
    {'nombre':'Carla Carlson', 'profesion':'Relaciones Publicas', 'resena':'Pick Me transformó nuestro proceso de contratación. La atención personalizada y el seguimiento constante que nos ofrecieron fueron impecables. Sus recomendaciones no solo se basaron en las habilidades técnicas, sino también en el ajuste cultural, lo que ha fortalecido nuestro equipo de trabajo de forma notable.','imagen':'carla.png'},
    {'nombre':'Elizabeth Battory', 'profesion':'Abogada', 'resena':'La orientación y el apoyo de Pick Me fueron fundamentales para mi transición profesional. Me ayudaron a encontrar una firma legal que no solo se ajusta a mis habilidades, sino que también valora mi experiencia. El proceso fue transparente y muy eficiente en cada etapa','imagen':'elizabeth.png'},
    {'nombre':'Homero Simpson', 'profesion':'Inspector de Seguridad', 'resena':'Pick Me me conectó con una empresa que realmente aprecia mis habilidades únicas en inspección de seguridad. El equipo de reclutamiento hizo un excelente trabajo al entender mis fortalezas y me colocó en un puesto que me desafía y me motiva. Estoy muy feliz con los resultados.','imagen':'homero.png'},
    {'nombre':'Matias del Rio', 'profesion':'Periodista', 'resena':'Como periodista, la credibilidad y el profesionalismo son clave. Pick Me demostró ambas cualidades en su servicio, encontrándome una oportunidad que encajaba perfectamente con mi trayectoria y mis objetivos. Su atención a los detalles y el seguimiento continuo me impresionaron.','imagen':'matias.png'},
    {'nombre':'Andres Bello', 'profesion':'Profesor', 'resena':'Busqué una nueva posición en el sector educativo por un tiempo sin éxito. Pick Me cambió eso al identificar una oportunidad que se alineaba perfectamente con mi filosofía de enseñanza. Me brindaron las herramientas y la confianza para tener éxito en las entrevistas.','imagen':'andres.png'},
    {'nombre':'Peter Griffin', 'profesion':'Ejecutivo', 'resena':'La plataforma de Pick Me hizo que la búsqueda de empleo fuera un proceso sencillo y sin estrés. Su equipo de profesionales me ayudó a pulir mi perfil y me presentó a empresas de alto calibre. Su servicio superó mis expectativas y los recomiendo encarecidamente.','imagen':'Peter.png'},
    {'nombre':'Claudia Jaramillo', 'profesion':'Dentista', 'resena':'Pick Me comprendió a la perfección la especialización que buscaba en mi carrera. La conexión que hicieron con la clínica dental correcta fue precisa, ahorrándome tiempo y esfuerzo en mi búsqueda. El resultado fue exactamente lo que esperaba y estoy muy agradecida.','imagen':'claudia.png'},
    {'nombre':'Horatio Nelson', 'profesion':'Marinero', 'resena':'Me encontraba en una situación laboral difícil hasta que conocí a Pick Me. Me conectaron con una oportunidad en el sector marítimo que ha sido la mejor decisión para mi carrera. El equipo fue muy profesional y su dedicación es admirable.','imagen':'Horatio.png'},
]

egresados=[
    {'nombre':'Leon S. Kennedy','empresa':'Umbrella CO.','opinion':'Pick Me me ofreció una oportunidad de carrera que superó mis expectativas en Umbrella CO. Su proceso fue rápido y preciso, identificando mis habilidades clave y conectándome con un rol que se alinea perfectamente con mi experiencia en seguridad. El equipo demostró un profesionalismo impecable, proporcionando un apoyo constante y un seguimiento que me hizo sentir valorado en cada paso del camino. Sin duda, recomendaría sus servicios a cualquiera que busque dar un giro positivo a su vida profesional.','imagen':'Leon-S.png'},
    {'nombre':'Ellen Ripley','empresa':'Weyland-Yutani','opinion':'Tras una búsqueda exhaustiva, Pick Me me contactó con una oportunidad única en Weyland-Yutani. La claridad de la comunicación y el conocimiento del sector por parte del consultor fueron impresionantes, lo que me dio una gran confianza en el proceso. Ellos entendieron a la perfección mi perfil, no solo en términos de experiencia técnica, sino también en mis aspiraciones de liderazgo. Gracias a su dedicación, he encontrado una posición donde puedo aplicar todas mis habilidades y crecer profesionalmente.','imagen':'Ellen_Ripley.png'},
    {'nombre':'Max Stone','empresa':'Vault-Tec Corporation','opinion':'Encontrar un puesto en el sector tecnológico puede ser complicado, pero Pick Me lo hizo increíblemente fácil. Su equipo de expertos analizó a fondo mi currículum y mi experiencia, presentándome a Vault-Tec Corporation como el lugar perfecto para mí. Me asesoraron durante todo el proceso de entrevista, desde la preparación hasta la negociación del contrato. Estoy sumamente agradecido por su ayuda y por haberme colocado en una empresa con un futuro tan prometedor.','imagen':'max.png'},
    {'nombre':'Claire Redfield','empresa':'Umbrella CO.','opinion':'Pick Me me abrió las puertas a una de las empresas más prestigiosas del sector. El proceso de selección que me propusieron fue personalizado y muy efectivo, enfocándose en mis fortalezas y en cómo estas podían beneficiar a Umbrella CO. Su equipo de profesionales me brindó retroalimentación invaluable y me preparó para cada fase de la entrevista, lo que me permitió mostrar lo mejor de mí. Su compromiso con mi éxito fue evidente en todo momento.','imagen':'claire.png'},
    {'nombre':'Sarah Connor','empresa':'Skynet','opinion':'Mi experiencia con Pick Me fue transformadora. Su equipo entendió mis objetivos de carrera y me presentó una oportunidad en Skynet que no habría encontrado por mi cuenta. Me guiaron con paciencia a través de cada paso del proceso, asegurándose de que me sintiera segura y preparada. Su habilidad para conectar el talento con las empresas adecuadas es inigualable y estoy muy contenta de haber confiado en ellos para mi futuro.','imagen':'sarah.png'},
    {'nombre':'Ronal McDonald','empresa':'Burger King','opinion':'El servicio de Pick Me es de primera clase. A pesar de los desafíos del sector, me encontraron una posición en Burger King que se ajustaba perfectamente a mis habilidades y ambiciones. Su consultor fue muy claro y directo, facilitando una transición sin problemas. Recomiendo a Pick Me a cualquier profesional que busque mejorar su trayectoria laboral con una guía experta y personalizada.','imagen':'ronal.png'},
    {'nombre':'Ted Kaczynski','empresa':'Meta','opinion':'Después de años trabajando de forma independiente, Pick Me me ayudó a reintegrarme al mundo corporativo de la mejor manera. Me conectaron con un puesto desafiante en Meta que valora la innovación y el pensamiento crítico. El apoyo que recibí durante las entrevistas y las negociaciones fue crucial para mi éxito, permitiéndome enfocarme en lo que realmente importa: mi trabajo. Recomiendo sus servicios a cualquiera que busque un cambio de carrera significativo.','imagen':'ted.png'},
    {'nombre':'Steve Jobs','empresa':'Microsoft','opinion':'Después de años trabajando de forma independiente, Pick Me me ayudó a reintegrarme al mundo corporativo de la mejor manera. Me conectaron con un puesto desafiante en Meta que valora la innovación y el pensamiento crítico. El apoyo que recibí durante las entrevistas y las negociaciones fue crucial para mi éxito, permitiéndome enfocarme en lo que realmente importa: mi trabajo. Recomiendo sus servicios a cualquiera que busque un cambio de carrera significativo.','imagen':'steve.png'},
]