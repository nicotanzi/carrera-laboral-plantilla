# Módulo cv

Todo lo necesario para armar un CV y una carta de presentación veraces, claros y adaptados a cada aviso. Las postulaciones en sí viven en `../postulaciones/` (ver su `AGENTS.md`).

## Contenido

| Ruta | Qué es | Quién lo edita |
|---|---|---|
| `maestro/logros.md` | Banco de logros: hechos, cifras y contexto reales, con fecha. **Fuente de verdad sobre los hechos** | El agente (con datos del usuario) o el usuario |
| `maestro/cv_maestro_es.md`, `maestro/cv_maestro_en.md` | Versiones largas con todas las experiencias. Punto de partida de cada CV nuevo | El agente |
| `plantilla/cv_ats.html` | Plantilla HTML/CSS de una columna, apta ATS y lista para imprimir a PDF | Solo a pedido del usuario |
| `plantilla/cv_ats.tex` | Plantilla LaTeX opcional (una columna, apta ATS) | Solo a pedido del usuario |
| `plantilla/build.py` | Genera HTML y PDF (o TeX/PDF con `--latex`) desde `cv.md` o `carta.md` | Solo a pedido del usuario |
| `archivo/` | CVs viejos de referencia. **No se versionan** (están en `.gitignore`) | El usuario |

## Generar un CV o carta

Desde la raíz del repo (solo requiere Python estándar, sin instalaciones extra):

```powershell
# CV: genera cv.html y, si hay Chrome o Edge, también Nombre_Apellido_CV.pdf
python cv/plantilla/build.py postulaciones/<carpeta>

# Carta de presentación: genera carta.html y Nombre_Apellido_Carta.pdf (o Cover_Letter.pdf con --en)
python cv/plantilla/build.py postulaciones/<carpeta> --carta
python cv/plantilla/build.py postulaciones/<carpeta> --carta --en

# Solo HTML (para abrir en el navegador y guardar con Ctrl+P -> Guardar como PDF)
python cv/plantilla/build.py postulaciones/<carpeta> --solo-html

# Modo LaTeX opcional (requiere pdflatex en el PATH)
python cv/plantilla/build.py postulaciones/<carpeta> --latex
python cv/plantilla/build.py postulaciones/<carpeta> --latex --solo-tex
```

El nombre del PDF se calcula automáticamente a partir de la primera línea `# Nombre Apellido` del archivo `.md` (por ejemplo, `Maria_Gomez_CV.pdf`). Si se necesita forzar otro nombre, se puede pasar `--nombre Nombre_Apellido`.

Después de generar, confirmá que el CV tenga **2 páginas o menos** (idealmente 1 página si el usuario tiene menos de ~7 años de experiencia) y la carta **1 página**.

## Formato de `cv.md` (lo que entiende `build.py`)

```markdown
# Nombre Apellido
**Título profesional**

Ciudad, País · email@ejemplo.com · +54 9 11 0000-0000 · [LinkedIn](https://linkedin.com/in/usuario)

## Perfil profesional
Párrafo breve adaptado al aviso.

## Experiencia
**Puesto** | Empresa | Mes AAAA - Mes AAAA
- Logro o responsabilidad concreta, empezando con verbo de acción.
- Otro logro con resultado medible si existe.

## Educación
**Título de estudio** | Institución | AAAA
Línea de detalle pegada debajo sin línea en blanco (opcional).

## Habilidades
**Categoría:** habilidad 1, habilidad 2, habilidad 3
```

## Reglas

- **No inventar ni inflar.** Todo hecho, cifra o responsabilidad tiene que estar en `maestro/logros.md` o haberlo confirmado el usuario en la sesión. Si falta un dato, preguntá o dejalo marcado como faltante.
- Cuando el usuario aporte un dato nuevo, agregalo a `maestro/logros.md` con fecha y pasalo a los maestros correspondientes (skill `actualizar-logros`). Respetá las marcas como "No va a los maestros".
- El PDF siempre lleva el nombre del usuario (`Nombre_Apellido_CV.pdf`), **sin nombre de empresa**: el recruiter ve el nombre del archivo.
- No edites `cv.html` ni `cv.tex` a mano: se regeneran desde `cv.md`.
- Formato ATS: una columna, títulos de sección estándar, sin tablas, íconos ni foto, y el mismo formato de fecha en todo el CV.
- Cada CV nuevo parte del maestro en el idioma del aviso, nunca de otra postulación.
