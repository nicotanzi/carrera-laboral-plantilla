---
name: empezar
description: Configurar el repositorio por primera vez en pocos minutos a partir de cualquier material que tenga el usuario (CV viejo pegado o en archivo, perfil de LinkedIn copiado o un resumen informal). Arma los borradores iniciales de logros.md y cv_maestro_es.md (y _en.md si aplica) sin bloquearlo con cuestionarios largos. Usar cuando el usuario recién arranca o dice "quiero empezar".
---

# Empezar (onboarding rápido)

Antes de empezar, leé `cv/AGENTS.md`. El objetivo es que el usuario quede listo para su primera postulación en pocos minutos, sin pedirle mil datos de golpe.

## 1. Recibir lo que tenga hoy

Aceptá cualquier formato que traiga el usuario:
- Un CV viejo pegado en el chat o guardado en `cv/archivo/`.
- Texto copiado de su perfil de LinkedIn.
- Un resumen informal en unos párrafos sobre en qué trabaja o trabajó.

Si todavía no pasó nada, pedile **una sola cosa simple**: *"Pegame tu CV actual, tu perfil de LinkedIn o contame en 5 líneas en qué trabajaste y qué estudiaste."*

## 2. Armar la base sin inventar

Con la información que dio el usuario:
1. **Completá `cv/maestro/logros.md`** con hechos reales: datos de contacto/identidad, cada experiencia, educación y habilidades/idiomas, con fecha de confirmación (`Confirmado (aaaa-mm-dd)`).
   - No inventes métricas, herramientas ni responsabilidades.
   - Si algo quedó vago (por ejemplo, fechas aproximadas o sin resultados medibles), dejalo tal cual y anotá un discreto `Falta: ...` para ir mejorándolo más adelante.
2. **Armá `cv/maestro/cv_maestro_es.md`** en el formato que entiende `cv/plantilla/build.py` (`cv/AGENTS.md`).
   - Solo armá `cv/maestro/cv_maestro_en.md` si el usuario menciona que también busca trabajo en inglés (si no, se crea la primera vez que aparezca un aviso en inglés).
3. **Si el usuario mencionó preferencias** (puestos buscados, modalidad, ubicación o salario), guardalas en `perfil/perfil_busqueda.md`. Si no dijo nada, no lo obligues a completarlo ahora.
4. **Actualizá `ESTADO.md`** dejando registrado que la base inicial ya está lista.

## 3. Cierre liviano e invitación a actuar

En tu respuesta final:
- Mostrá en 3–5 líneas qué quedó cargado.
- Proponé **como máximo 3 preguntas opcionales y rápidas** para enriquecer lo más importante (por ejemplo, algún resultado concreto del último trabajo, datos de contacto faltantes o si busca también en inglés).
- Invitalo directamente a probar el flujo: *"Con esto ya podés pegar tu primer aviso laboral y decirme 'nueva postulación' para sacar tu primer CV adaptado."*
