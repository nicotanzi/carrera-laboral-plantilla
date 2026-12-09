---
name: nueva-postulacion
description: Crear una postulación a partir de un aviso pegado por el usuario: carpeta, aviso.md, CV adaptado y HTML/PDF, carta de presentación si corresponde, notas.md, fila en seguimiento.md y actualización de ESTADO.md. Usar cuando el usuario pase un aviso nuevo o diga "nueva postulación".
---

# Nueva postulación

Antes de empezar, leé `cv/AGENTS.md` y `postulaciones/AGENTS.md`.

Si `cv/maestro/logros.md` todavía está vacío, corré primero `empezar` (o pedile al usuario que pegue su CV actual / resumen breve) antes de armar el CV.

## 0. Revisar encaje y duplicados

1. Si `perfil/perfil_busqueda.md` tiene criterios cargados (expectativa salarial, modalidad, exclusiones), contrastá el aviso con lo que esté definido ahí. Si hay un choque claro (por ejemplo, una exclusión explícita o salario publicado muy por debajo del mínimo), avisale al usuario y preguntá si sigue antes de invertir tiempo. Si `perfil_busqueda.md` está vacío o el usuario pidió explícitamente la postulación, seguí adelante sin trabar.
2. Revisá `postulaciones/seguimiento.md`: si ya existe una postulación a la misma empresa y puesto, avisá para no duplicarla.

## 1. Carpeta y aviso

1. Creá `postulaciones/AAAA-MM_Empresa_Puesto-Corto/` (sin espacios ni acentos; agregá `_ID` al final si el aviso tiene un código útil).
2. Guardá el aviso completo en `aviso.md`. Arriba: empresa, puesto, link (si lo pasó), fuente y fecha de guardado.

## 2. CV adaptado

1. **Idioma:** el del aviso. Partí del maestro en ese idioma (`cv/maestro/cv_maestro_es.md` o `cv_maestro_en.md`), nunca de otra postulación. Si el aviso está en inglés y `cv_maestro_en.md` todavía está vacío, armalo primero desde `logros.md`.
2. **Escribí `cv.md`:**
   - título y perfil profesional reescritos para el puesto, usando el vocabulario natural del aviso;
   - bullets reordenados y redactados para priorizar lo que pide el aviso, recortando lo menos relevante;
   - habilidades ordenadas por relevancia;
   - extensión objetivo: **1 a 2 páginas máximo**.
3. **Solo hechos reales** de `cv/maestro/logros.md` o confirmados por el usuario en la sesión. Respetá marcas como "No va a los maestros" (se usa solo cuando el aviso lo pide).
4. **Generá el HTML y PDF:**
   ```powershell
   python cv/plantilla/build.py postulaciones/<carpeta>
   ```
   (Si el usuario prefiere LaTeX y tiene `pdflatex`, usá `--latex`).
   Si el script no generó el PDF automáticamente (porque no encontró Chrome/Edge), indicá al usuario el comando o los pasos simples para abrir `cv.html` y guardar como PDF con `Ctrl+P`.

## 2b. Carta de presentación (opcional)

Si el aviso pide explícitamente una carta de presentación, es de tipo "Solicitud sencilla" / "Easy Apply" o el usuario la pidió, corré `skills/carta-presentacion/SKILL.md`. Si no, ofrecela brevemente al final.

## 3. Notas

Escribí `notas.md` con tres secciones:
- `## Decisiones del CV` (qué se priorizó y qué se recortó)
- `## Puntos débiles a preparar para entrevista` (requisitos del aviso que el CV no cubre o cubre parcialmente)
- `## Contactos y entrevistas` (vacía si todavía no hay)

## 4. Registro

1. Agregá la fila en `postulaciones/seguimiento.md` con estado `CV listo`.
2. Actualizá `ESTADO.md` (`Postulaciones abiertas`, `Retomar desde acá` y una línea en `Historial breve`).

## 5. Reporte final

Devolvé un resumen corto y accionable:
- Ruta del archivo generado (`Nombre_Apellido_CV.pdf` o `cv.html`).
- Qué requisitos del aviso no cubre el CV (si hay).
- **1 o 2 preguntas concretas opcionales** sobre datos o métricas que mejorarían este CV y sumarían a `logros.md` (mejora progresiva, sin abrumar).
- Recordale que cuando se postule te avise para pasarlo a `Enviada` (skill `novedad-postulacion`).

Nunca envíes la postulación ni completes un formulario hasta el Submit en nombre del usuario.
