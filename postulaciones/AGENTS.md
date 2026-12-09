# Módulo postulaciones

Una carpeta por postulación y un tracker, `seguimiento.md`.

## Carpeta de una postulación

Nombre: `AAAA-MM_Empresa_Puesto-Corto`, sin espacios ni acentos y con las palabras del puesto separadas por guiones. Si el aviso tiene un ID útil, podés sumarlo al final (`_ID`). Ejemplo: `2026-05_Acme_Coordinacion-Operaciones`.

| Archivo | Contenido |
|---|---|
| `aviso.md` | El aviso completo. Arriba: empresa, puesto, link (si hay), fecha de guardado y fuente |
| `cv.md` | El CV adaptado (formato en `../cv/AGENTS.md`) |
| `cv.html` / `Nombre_Apellido_CV.pdf` (o `cv.tex`) | Generados con `build.py`. No se editan a mano |
| `carta.md` / `carta.html` / `Nombre_Apellido_Carta.pdf` | Carta de presentación, solo si el formulario la pide, es Solicitud sencilla / Easy Apply o el usuario la pide (skill `carta-presentacion`) |
| `notas.md` | Tres secciones fijas: `## Decisiones del CV`, `## Puntos débiles a preparar para entrevista` y `## Contactos y entrevistas` |

## `seguimiento.md`

Es la **fuente de verdad del estado** de cada postulación. Una fila por postulación:

`| Fecha | Empresa | Puesto | Idioma | Estado | Próximo paso | Carpeta |`

- **Fecha:** la del envío si ya se envió; si no, la de creación de la carpeta.
- **Próximo paso:** una acción o una espera con fecha de revisión (por ejemplo, "Esperar respuesta (revisar ~2026-05-25)").

Estados:

| Estado | Significa |
|---|---|
| `CV en preparación` | Hay carpeta, pero falta el CV final o el PDF/HTML |
| `CV listo` | El CV está listo; falta que el usuario se postule |
| `Enviada` | El usuario se postuló. Se escribe con la fecha: `Enviada (2026-05-11)` |
| `Entrevista RRHH`, `Entrevista técnica`, `Entrevista final` | Proceso en curso. Detalle en `notas.md` |
| `Oferta` | Hay una oferta concreta |
| `Rechazada` | La empresa respondió que no |
| `Sin respuesta` | Pasaron 21 días desde el envío sin novedad |
| `Descartada` | El usuario decidió no seguir |

Cada cambio de estado se refleja también en `../ESTADO.md › Postulaciones abiertas`.

## Reglas

- Sin datos sensibles de terceros más allá de nombre, rol y canal de contacto profesional.
- Una postulación cerrada no se borra: queda con su estado final para que el usuario pueda ver qué fuentes y versiones de CV le funcionan mejor.
