---
name: preparar-entrevista
description: Preparar al usuario para una entrevista de una postulación existente: preguntas probables, respuestas basadas en sus logros reales, puntos débiles, ejercicios o casos del área, salario y preguntas para hacer. Usar cuando el usuario diga "preparame para la entrevista de X" o una postulación pase a entrevista.
---

# Preparar una entrevista

1. **Juntá el contexto** de la carpeta de la postulación: `aviso.md`, el `cv.md` enviado, `notas.md` (decisiones, puntos débiles, contactos) y `cv/maestro/logros.md`. Si falta saber qué etapa es (RRHH, técnica, caso práctico, final), con quién o cuánto dura, preguntale al usuario (o armá la guía para la etapa más probable indicando el supuesto).
2. **Armá la preparación** en `postulaciones/<carpeta>/entrevista_<etapa>.md` (por ejemplo `entrevista_rrhh.md` o `entrevista_tecnica.md`):
   - **Presentación breve ("Contame sobre vos"):** 1 minuto, conectando su recorrido real con lo que busca el aviso.
   - **Preguntas probables** según la etapa y el aviso, con una respuesta sugerida para cada una basada únicamente en `logros.md` (en formato situación, acción y resultado). Si falta un detalle o métrica, marcalo como *(dato a confirmar)*.
   - **Puntos débiles** frente al aviso (de `notas.md`) y cómo responderlos con honestidad y foco en aprendizaje o experiencia transferible.
   - **Caso práctico o preguntas específicas del área:** si es entrevista técnica o con el responsable del área, incluí 2 o 3 preguntas o situaciones prácticas típicas del rubro del aviso para practicar en voz alta.
   - **Expectativa salarial y condiciones:** usá lo que figure en `perfil/perfil_busqueda.md` si el usuario lo cargó; si no, sugerí definir un rango antes de la charla sin inventar cifras.
   - **Preguntas para hacerle a la empresa:** de 3 a 5 preguntas concretas sobre el rol, el equipo y los objetivos de los primeros meses.
3. **Actualizá `notas.md › Contactos y entrevistas`** con la etapa y fecha, y dejá una línea en `ESTADO.md › Historial breve`.

Si el usuario aporta datos o logros nuevos durante la preparación, guardalos con `actualizar-logros`.
