---
name: carta-presentacion
description: Escribir la carta de presentación de una postulación existente (carta.md + HTML/PDF de 1 página), a partir del aviso, el cv.md de la postulación y logros.md. Usar cuando el formulario pida carta, sea Solicitud sencilla / Easy Apply o el usuario la pida.
---

# Carta de presentación

Antes de empezar, leé `cv/AGENTS.md` y `postulaciones/AGENTS.md`. La postulación tiene que existir: si no hay carpeta, corré primero `nueva-postulacion`.

## Qué leer

1. `aviso.md`: requisitos, responsabilidades, equipo/producto y persona de contacto si figura.
2. `cv.md` de la postulación: la carta usa los mismos hechos y el mismo título, sin contradecirlo.
3. `cv/maestro/logros.md`: única fuente de hechos y cifras.
4. `notas.md`: decisiones del CV, brechas y contactos. Si hay un recruiter con nombre, dirigí la carta a esa persona.

## Reglas de contenido

- **Largo:** de 250 a 350 palabras en el cuerpo (máximo 400), en **1 página**, dividida en 3 o 4 párrafos cortos.
- **Idioma:** el del aviso, igual que el CV.
- **Saludo:** si se conoce el nombre, usalo ("Estimada María:", "Dear Ms. Molina,"). Si no, "Estimado equipo de <Empresa>:" o "Dear <Company> Hiring Team,". Nunca "A quien corresponda" ni "To whom it may concern".
- **Párrafo 1 (gancho):** el puesto, en una oración por qué encaja el candidato y su experiencia o logro más relevante para ese aviso.
- **Párrafos 2 y 3 (evidencia):** elegí los 2 o 3 requisitos que más pesan en el aviso y conectalos con hechos concretos de `logros.md` (qué hizo, en qué contexto y qué resultado tuvo). Usá el vocabulario del aviso, sin repetir el CV bullet por bullet.
- **Por qué esta empresa:** 1 o 2 oraciones sobre algo específico del aviso. Si el aviso no da contexto real de la empresa, omitilo antes que inventar entusiasmo genérico.
- **Requisitos no cubiertos:** no pidas disculpas por ellos. Si alguno es importante, tendé un puente con experiencia real relacionada, nunca inventes.
- **Cierre:** una oración de disponibilidad para conversar y la firma. No menciones salario ni modalidad en la carta.
- **Tono:** profesional, directo y humano, en primera persona, con verbos activos.

### Frases prohibidas (suenan genéricas o a IA)

No las uses ni las parafrasees:
- ES: "Me dirijo a ustedes", "por medio de la presente", "quisiera expresar mi interés", "me apasiona", "apasionado por", "perfil proactivo", "dinámico", "sinergia", "valor agregado", "en el cambiante mundo de", "no dudo que", "sería un honor", "estoy convencido de que soy el candidato ideal".
- EN: "I am writing to express my interest", "I am excited to apply", "passionate about", "dynamic", "fast-paced environment", "ever-evolving landscape", "leverage", "synergy", "fostering", "the opportunity to contribute", "I believe I would be a great fit", "team player", "thrilled".

Si una oración serviría igual para cualquier otra empresa, reescribila o borrala.

## Formato de `carta.md`

Copiá el encabezado (nombre, título y línea de contacto) tal cual del `cv.md` de la postulación:

```markdown
# Nombre Apellido
**<mismo título que cv.md>**

<misma línea de contacto que cv.md>

## <"Carta de presentación - <Puesto>, <Empresa>" o "Cover Letter - <Role>, <Company>">

<Saludo>

<Párrafo 1>

<Párrafo 2>

<Párrafo 3>

<Cierre>

<"Saludos cordiales," o "Best regards,">

<Nombre Apellido>
```

Cada bloque va separado por una línea en blanco, incluidas la despedida y la firma.

## Generar el HTML / PDF

Desde la raíz del repo:

```powershell
python cv/plantilla/build.py postulaciones/<carpeta> --carta
# Si la carta está en inglés:
python cv/plantilla/build.py postulaciones/<carpeta> --carta --en
```

Esto genera `carta.html` y `Nombre_Apellido_Carta.pdf` (o `Nombre_Apellido_Cover_Letter.pdf`), sin pisar el CV. Confirmá que entre en **1 página**.

## Autoverificación y registro

Antes de terminar:
1. Comprobá que cada hecho esté en `logros.md` y coincida con `cv.md`.
2. Comprobá que no haya frases prohibidas ni menciones por error a otra empresa.
3. En `notas.md › Decisiones del CV`, sumá una línea `Carta:` indicando los 2 o 3 hechos elegidos.
4. Sumá una línea breve al `Historial breve` de `ESTADO.md`.

Nunca subas ni envíes la carta por el usuario.
