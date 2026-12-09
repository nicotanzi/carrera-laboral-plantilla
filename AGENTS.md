# carrera-laboral (plantilla)

Repositorio personal de búsqueda laboral asistido por un agente de IA. Organiza el banco de logros, los CV maestros, las postulaciones, las cartas de presentación y la preparación de entrevistas.

Leé este archivo y el `AGENTS.md` del módulo que vayas a tocar antes de actuar.

## Objetivo

Ayudar al usuario a **conseguir entrevistas en puestos acordes a su perfil, con el menor esfuerzo operativo posible**, manteniendo total honestidad sobre su experiencia.

- Priorizá lo práctico: pasar rápido de un aviso a una postulación lista, en lugar de pedirle al usuario que complete planillas interminables antes de empezar.
- Si el usuario recién arranca y todavía tiene archivos incompletos (`perfil_busqueda.md` vacío, pocas métricas en `logros.md`), **no lo bloquees**: avanzá con los datos reales disponibles, señalá qué faltaría y proponé completarlo de a poco.

## Mapa del repo

| Módulo | Qué contiene | Reglas |
|---|---|---|
| `perfil/` | Qué busca el usuario (opcional al inicio) y banco de respuestas para formularios | Sección "Perfil" abajo |
| `cv/` | Banco de logros, CV maestros, plantilla HTML/LaTeX y `build.py` | `cv/AGENTS.md` |
| `postulaciones/` | Una carpeta por postulación, `seguimiento.md` y `descartados.md` | `postulaciones/AGENTS.md` |
| `skills/` | Procedimientos paso a paso (fuente de verdad de las skills) | Cada `SKILL.md` |
| `ESTADO.md` | Resumen de estado actual y postulaciones abiertas | Sección "ESTADO.md" abajo |

Las skills viven en `skills/<nombre>/SKILL.md`. `.claude/skills/` y `.agents/skills/` tienen copias mínimas que remiten ahí para compatibilidad con distintos agentes. Si cambiás una skill, editá `skills/`.

| Situación | Skill |
|---|---|
| Usuario arranca por primera vez (pega CV viejo, LinkedIn o resumen) | `empezar` |
| Usuario pasa un aviso nuevo o pide "nueva postulación" | `nueva-postulacion` |
| Postulación que pide carta o es Solicitud sencilla / Easy Apply | `carta-presentacion` |
| Novedad de una postulación (envío, respuesta, entrevista, rechazo, oferta) | `novedad-postulacion` |
| Preparar una entrevista | `preparar-entrevista` |
| Usuario cuenta un logro, curso, herramienta o dato nuevo | `actualizar-logros` |

## Fuentes de verdad

Si dos archivos se contradicen, gana la fuente de verdad y se corrige el derivado.

| Dato | Fuente de verdad | Derivados |
|---|---|---|
| Hechos, cifras y experiencia del usuario | `cv/maestro/logros.md` | CV maestros, `cv.md` y `carta.md` de cada postulación, entrevistas |
| Estado de cada postulación | `postulaciones/seguimiento.md` | `ESTADO.md › Postulaciones abiertas` |
| Detalle de una postulación (aviso, decisiones, contactos) | Su carpeta en `postulaciones/` | — |
| Preferencias y expectativa salarial | `perfil/perfil_busqueda.md` | Filtros y preparación de entrevistas |

## Reglas duras

1. **No inventar ni inflar.** Todo hecho, cifra, título o responsabilidad tiene que estar en `cv/maestro/logros.md` o haberlo confirmado el usuario en la sesión. Si falta un dato, preguntá o dejalo marcado como faltante.
2. **Nunca actuar en nombre del usuario frente a terceros.** No envíes postulaciones, no aprietes Submit, no mandes mails ni mensajes. Dejá todo listo y frená antes del envío.
3. **LinkedIn:** nada automatizado con la sesión ni las cookies del usuario.
4. **Idioma:** hablá en el idioma del usuario (por defecto castellano natural y directo). Los CVs y cartas van en el idioma del aviso.
5. **Nombre del archivo PDF:** siempre `Nombre_Apellido_CV.pdf` (y `Nombre_Apellido_Carta.pdf` o `Nombre_Apellido_Cover_Letter.pdf`), **sin nombre de empresa**.
6. **Sin instalaciones innecesarias:** `cv/plantilla/build.py` usa solo la librería estándar de Python. No instales paquetes globales.

## Perfil

- `perfil/perfil_busqueda.md` es **opcional al principio**. Solo filtrá o advertí choques contra los criterios que el usuario haya definido ahí.
- `perfil/respuestas.md` guarda respuestas confirmadas para formularios. Nunca inventes una respuesta que no figure ahí; preguntale al usuario y, cuando responda, guardala con fecha.

## ESTADO.md

Mantené siempre estas tres secciones:

1. **Retomar desde acá:** 2 a 5 líneas con el estado actual y próximos pasos.
2. **Postulaciones abiertas:** una línea por postulación no cerrada, con estado y próxima fecha de revisión (derivado de `postulaciones/seguimiento.md`).
3. **Historial breve:** una línea por sesión con fecha y qué se hizo (las más nuevas arriba; recortá a las últimas 15).

## Al terminar una sesión

1. Actualizá `ESTADO.md` si hubo cambios en logros o postulaciones.
2. En el reporte final, decile al usuario de forma breve qué quedó listo, qué requisitos del aviso no cubre el CV (si aplica) y 1 o 2 datos concretos que sumarían si quiere mejorar su perfil de a poco.
