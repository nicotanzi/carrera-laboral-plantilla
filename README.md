# Plantilla de búsqueda laboral con IA

Este repositorio te ayuda a **adaptar tu CV y tu carta de presentación a cada aviso en pocos minutos**, llevar el registro de tus postulaciones y preparar entrevistas, usando un agente de IA (Claude Code, Codex, Antigravity, Cursor u otro compatible con `AGENTS.md`).

La idea es simple: **no tenés que completar mil archivos antes de empezar**. Pegás lo que ya tenés hoy, sacás tu primer CV adaptado en 5 minutos, y el sistema va mejorando solo a medida que te postulás.

---

## Empezá en 5 minutos

### 1. Abrí tu agente en esta carpeta

Abrí tu herramienta de IA **en la raíz de esta carpeta** (no en una subcarpeta), así lee automáticamente `AGENTS.md` / `CLAUDE.md` y las skills.

### 2. Pasale tu punto de partida (sin formato especial)

No hace falta que sea prolijo. Podés pegar tu CV actual, copiar el texto de tu perfil de LinkedIn o simplemente contar en un párrafo tu experiencia. Escribile algo así:

> Quiero empezar a usar este repo. Acá está mi CV actual (o mi experiencia): [pegá el texto]

El agente arma tus archivos base (`cv/maestro/logros.md` y `cv/maestro/cv_maestro_es.md`) solo con lo que le diste, sin inventar nada.

### 3. Pegá tu primer aviso laboral

En cuanto tengas una búsqueda que te interese, pegá el aviso completo y decile:

> Nueva postulación. Este es el aviso de [empresa]: [pegá el aviso]

El agente va a:
1. Crear una carpeta para esa postulación en `postulaciones/`.
2. Adaptar tu CV al vocabulario y los requisitos de ese aviso.
3. Generar el archivo listo para guardar en PDF (con tu nombre, sin el nombre de la empresa).
4. Anotar qué requisitos cubrís bien y qué puntos conviene reforzar si te llaman.
5. Registrar la postulación en `postulaciones/seguimiento.md`.

> **Consejo:** empezá una conversación nueva para cada postulación distinta, así el agente no mezcla el contexto de una empresa con otra.

---

## Mejora progresiva (de a poco)

No te trabes el primer día intentando recordar cada número o definir cada detalle de tu perfil.

- **Al principio:** alcanza con tu experiencia básica.
- **Con cada postulación:** al terminar un CV, el agente te va a decir *"si tenés algún número o detalle sobre X, sumaría mucho"*. Si lo tenés, se lo contás y él lo guarda en `cv/maestro/logros.md` para todas tus futuras postulaciones.
- **Cuando quieras:** podés ir completando `perfil/perfil_busqueda.md` (qué puestos buscás, modalidad, expectativa salarial) y `perfil/respuestas.md` (respuestas frecuentes para formularios).

---

## Qué decirle al agente en el día a día

| Situación | Ejemplo de qué escribirle |
|---|---|
| **Arrancar desde cero** | *"Quiero empezar. Acá está mi CV viejo / LinkedIn: ..."* |
| **Postularte a un aviso nuevo** | *"Nueva postulación. Este es el aviso de [Empresa]: ..."* |
| **Pedir o ajustar una carta de presentación** | *"Armame la carta de presentación para la postulación de [Empresa]."* |
| **Ajustar un CV ya armado** | *"En el CV de [Empresa], destacá más mi experiencia coordinando proveedores y recortá el trabajo de 2019."* |
| **Sumar un logro, curso o dato nuevo** | *"Agregá a mis logros: terminé el curso de gestión de proyectos y en mi último rol reduje los tiempos de entrega un 20%."* |
| **Registrar una novedad** | *"Ya me postulé a [Empresa]"* / *"Me llamaron de [Empresa], tengo entrevista el jueves a las 15."* / *"Me rechazaron de [Empresa]."* |
| **Preparar una entrevista** | *"Preparame para la entrevista de [Empresa]."* |
| **Ver cómo viene tu búsqueda** | *"¿Qué postulaciones tengo listas para enviar o esperando respuesta hace más de dos semanas?"* |

---

## Cómo se genera el PDF (cero instalaciones pesadas)

El script `cv/plantilla/build.py` usa **solo Python estándar** (no tenés que instalar librerías):

1. **Modo automático (por defecto):** genera un archivo `cv.html` limpio (una columna, apto para sistemas ATS). Si tenés **Google Chrome o Microsoft Edge** en tu computadora, el script genera además `Nombre_Apellido_CV.pdf` automáticamente.
2. **Si no se genera el PDF automáticamente:** abrí el archivo `cv.html` en tu navegador, tocá **`Ctrl + P`** (o `Cmd + P` en Mac), elegí **Guardar como PDF** y desactivá "Encabezados y pies de página".
3. **Modo LaTeX (opcional):** si ya usás LaTeX (`pdflatex`), podés pedirle al agente o correr `python cv/plantilla/build.py postulaciones/<carpeta> --latex`.

---

## Qué hay en cada carpeta

No hace falta que edites casi nada a mano: ante la duda, pedíselo al agente.

| Carpeta o archivo | Qué guarda | ¿Lo tocás vos? |
|---|---|---|
| `ESTADO.md` | Resumen de en qué estás y qué postulaciones tenés abiertas | No, lo actualiza el agente |
| `cv/maestro/logros.md` | Tu "memoria": hechos, responsabilidades y logros reales | Opcional (o se lo contás al agente) |
| `cv/maestro/cv_maestro_es.md` / `_en.md` | Tu CV largo de base en cada idioma | Mejor pedírselo al agente |
| `perfil/perfil_busqueda.md` | Qué buscás, modalidad y expectativa salarial (opcional) | Cuando quieras |
| `perfil/respuestas.md` | Tus respuestas guardadas para formularios de postulación | Cuando quieras |
| `postulaciones/seguimiento.md` | Tabla con todas tus postulaciones y su estado | Sí, o pedíselo al agente |
| `postulaciones/<carpeta>/` | Todo lo de una postulación: aviso, CV, carta, PDF y notas | `notas.md` si querés |
| `cv/plantilla/` | Código y plantillas que generan el HTML/PDF | No |
| `cv/archivo/` | Lugar opcional para guardar tus CVs viejos (no se sube a Git) | Libre |

---

## Cómo sacar mejores CVs

El agente tiene **prohibido inventar datos**: si un logro o número no está en `logros.md` ni se lo contaste, no lo va a agregar. Cuanto más concreto seas cuando le contás tu experiencia, mejor queda el CV:

- **Qué hiciste vos** (no solo "el equipo"): coordiné, diseñé, vendí, negocié, resolví, enseñé...
- **Escala:** cuántas personas, clientes, pedidos, proyectos, locales o presupuesto.
- **Resultado:** qué mejoró, qué problema evitaste, cuánto tiempo o costo ahorraste.

Si no tenés un número exacto, decile *"aproximadamente"* o *"más de"*: el agente lo redacta de forma honesta.
