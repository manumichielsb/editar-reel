# Perfil de cliente: The Law Offices of Sean R. Whitworth

Perfil de marca para `/editar-reel`. Solo branding y reglas de edición: **nunca** se guardan clips ni renders en el repo.

## Cliente
- Firma: **The Law Offices of Sean R. Whitworth** (abogado: **Sean R. Whitworth**, "Attorney Whitworth").
- Especialidad: **Divorce and Family Law**, flat fee ("One Fee, Quoted Upfront").
- Ubicación: Marietta, Georgia (Cobb County, North Metro Atlanta). En el State Bar of Georgia desde 2008.
- Web: https://www.seanwhitworth.com/ · Instagram: @lawofficesofseanwhitworth
- Paralegal: Michelle Cassell.

## Identidad visual (relevada de la web y la paleta del cliente)
| Uso | Color |
|---|---|
| Azul marino principal (paleta) | `#00287F` |
| Azul marino de la web (botones, fondos) | `#001973` |
| Gris | `#5E5E5E` |
| Blanco / negro | `#FFFFFF` / `#000000` |

- Tipografías de la web: Albert Sans (texto), Open Sans, Cormorant Garamond (titulares serif); el logo usa una serif
  de versalitas. En el reel se usan sus equivalentes incluidas en la skill: **Montserrat Bold** (subtítulos,
  sans limpia y contemporánea) y **DM Serif Display** (títulos, eco de la serif del logo).
- Logo: `assets/logo-white.png` (blanco, fondo transparente, 462x112, de la web) para poner sobre video;
  `assets/logo-color.jpg` (azul sobre blanco) para fondos claros. **Nunca deformar, recolorear ni recortar**:
  escalar siempre proporcional (solo `w`), con aire alrededor.

## Look de edición
- Profesional, moderno, elegante, minimalista. Subtítulos blancos con sombra suave; los destacados en
  MAYÚSCULA sobre una píldora azul marino `#00287F` (blanco sobre azul se lee en cualquier fondo).
- Un destacado cada 6-10 s, solo términos clave (custody, child support, flat fee, alimony...). Menos es más.
- Animación suave (`soft`), sin rebotes ni inclinaciones. Zooms sutiles (1.0 / 1.15-1.2), sin flashes blancos.
- **Nada de:** emojis, stickers, `scribble`, brillitos, `light` de color, grade `cine`/`film`, transiciones
  exageradas. Efectos de sonido al mínimo (`sfx.gain` 0.35, sin pop en destacados; como mucho un whoosh suave
  en un corte a pantalla completa).
- B-roll de stock sobrio (oficinas, documentos, familias, tribunales genéricos), sin logos ni caras reconocibles
  de terceros. Escenas `stat`/`text`/`checklist` con acento `#00287F`.
- Cierre: **opcional, nunca automático**. Solo se agrega si la persona lo pide para ese reel. Si lo pide:
  minimalista y profesional, el logo blanco (`assets/logo-white.png`) centrado sobre el video oscurecido, o la tarjeta
  `profile` con nombre y usuario. **Nunca** seguidores, publicaciones ni seguidos (no pasar `followers`, `posts`
  ni `following`), sin sonidos de "Seguir" (`sfx: null`).
- Entrega: MP4 1080x1920 (la copia `-celu.mp4` de `check.py`); el 4K queda disponible si se pide.

## Idioma y contenido
- Audio y subtítulos en **inglés estadounidense** (`"language": "en"`). Ortografía US (counseling, favor...).
- Terminología a respetar: divorce, contested / uncontested divorce, child custody (legal / physical custody),
  visitation, parenting time, child support, modification, alimony, legitimation, contempt of court,
  protective order, prenuptial agreement, flat fee, consultation, State of Georgia, Cobb County.
- `--prompt` sugerido para Whisper: `Sean R. Whitworth, Whitworth, Marietta, Georgia, Cobb County, alimony,
  legitimation, prenuptial, contempt of court, protective order, flat fee, Michelle Cassell`.
- **Nunca** agregar información legal, afirmaciones ni promesas que Sean no dijo. Los textos en pantalla salen
  de sus palabras. No tocar su cara ni su voz, ni cambiar el sentido de lo que dice.

## Frases clave: cita arriba de la cabeza, nunca pantalla negra
- **No usar escenas `text` con fondo oscuro** (no le gustan: se ven vacías y duplican el subtítulo).
- Para remarcar una frase de Sean: sus palabras salen como cita arriba de la cabeza, Sean sigue en cámara.
  Un `title` por renglón con `"quote": true`, `size` 76, `y` 236 + 112 por renglón, mismo `end` para todos (0.35 s
  después de la última palabra), `sfx` null, cada renglón entra cuando lo dice. Sacar de `captions.json` los
  subtítulos de esos segundos (no duplicar). Después de cada `build.py` correr
  `python3 clientes/herramientas/quote_font.py <proyecto>` (las pone en Montserrat ExtraBold blanca con sombra);
  sin ese paso salen en DM Serif.

## Notas técnicas (aprendidas en el primer reel)
- Destacados de dos palabras: en `captions.json` la primera palabra termina en espacio duro (`"HIDING "`); si no,
  la píldora las pega ("CREDITCARDS") cuando entran en una línea. `emphSize` 120 (en 96-104 la píldora puede salirse).
- Escenas a pantalla completa: subtítulos de esos segundos en `"y": 1400` para que no pisen el contenido; textos de
  `scene` en blanco (el azul marino no se lee sobre el fondo oscuro), sin `*resaltado*`.
- Grabaciones de Sean: plano abierto en su escritorio, cabeza en el tercio superior izquierdo. Encuadres que
  funcionan: zoom 1.2 (cx 0.42, cy 0.45) y 1.5 (cx 0.40, cy 0.40). Iconos `anim` a la derecha, `style: badge`.
- Videos largos de Drive: bajarlos con
  `curl -L "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"` (el conector no
  sirve para archivos de cientos de MB). Requiere que el archivo esté compartido por link.

## Caption de Instagram
Al entregar cada reel, proponer el texto de la publicación siguiendo `captions-instagram.md`.

## Estilos para alternar (que los reels no se vean iguales)
**Usar el estilo C ("editorial") por defecto** (dic. 2026): es el que la persona pidió para los reels de Sean, como los ejemplos de referencia de un med spa. Un reel en estilo B (dic. 2026) fue rechazado: "no es el estilo que habíamos estado haciendo". Los estilos A y B quedan solo si la persona los pide.

### Estilo A: "clásico"
- Título gancho en DM Serif blanco arriba de la cabeza; secciones con `title` serif.
- Íconos `anim` en `style: badge` (fondo blanco, línea azul marino). Sin sonidos (`sfx` null en todo, `sfx.gain` 0.35).
- Frases clave como cita arriba de la cabeza (ver arriba).

### Estilo B: "dinámico" (preferido)
- **Gancho en sans** (cita arriba de la cabeza, `quote: true`): 2-3 renglones cortos de 96 px que entran uno tras
  otro (0.3 s), `y` 250 + 108 por renglón, con `sfx: "whoosh-simple"` en el primero. Empezar en `start` 0.06 o
  más: un sonido antes de 0 se descarta.
- **`steps`** (chips con flechas) arriba (`y` 280) para cualquier proceso que describa, 3 pasos de 1 palabra
  sacados de sus palabras (ej. Discovery → Disclose → Divide), `size` 56, `color` `#00287F`, sin `highlight`
  (el chip resaltado queda negro sobre azul y no se lee). Cada chip suena con un pop suave.
- **Íconos `anim` en `style: line`** blancos (`color` y `accent` `#FFFFFF`), 1 o 2 por reel, con `sfx` "ding" en
  uno solo.
- Cita final arriba de la cabeza con `sfx: "swoosh"` y zoom lento de cámara (`zooms` 1.12 durante la cita).
- **Sonidos:** unos 5-6 por reel, `sfx.gain` 0.5, nunca en los destacados (`emphSfx` null).

### Íconos ya usados (no repetir en reels seguidos)
- Reel "Hiding Money": money, search, lock. Reel "Debt": money. Reel "Emptying Bank Accounts": bell, chart.
- Reel "New Partner": list, clock. Reel "Children Involved": bulb, heart.
- Sin usar todavía: calendar, chat, send, check, user, trophy, bolt, phone, mail.

### Plano cerrado (Sean de saco azul, video 1080x1920 ya vertical)
- La cara ocupa el tercio de arriba (y 170-780): **nada de texto arriba de la cabeza**. Gancho, citas y `steps` van
  sobre el saco, debajo del mentón (`y` 850-880); se leen perfecto blanco sobre azul marino.
- Íconos `anim` arriba a la derecha sobre la pared: `x` 800, `y` 330, `size` 220.
- Sin punch-ins fuertes (la fuente es 1080): zoom 1.0 / 1.1 (cy 0.32) y 1.08 en la cita final.
- Chips de `steps` de 1-2 palabras, `size` 50 (con 3 chips largos no entran en el ancho).

### Puntos de corte (Sean alarga el final de las palabras)
- Whisper y `silencedetect` marcan el final de palabra demasiado temprano en Sean: el "-tion" de "litigation" o el
  final de "matters" quedaban cortados. Antes de fijar cada `out`, medir el volumen cada 20 ms en el original
  (RMS de ventanas de 320 muestras a 16 kHz) y cortar en el primer valle de menos de -35 dB después de la palabra,
  sin agarrar la siguiente. Al final del reel, dejar que la última palabra se apague entera.

### Estilo C: "editorial" (ejemplos de referencia de un med spa, dic. 2026)
Guía general: `clientes/estilos/estilo-c-editorial.md`. Con el branding de Sean:
- Tarjetas crema `#F7F4EE` con tinta azul marino `#00287F`, bajadas en gris `#5E5E5E`; tono claro `#C9D6F2` solo
  dentro del banner azul. Serif: **Cormorant Garamond** 600 / 600 itálica (la de su web; Fontsource, OFL), copiar
  los `.woff2` a `<proyecto>/assets/fonts/`.
- Subtítulos Montserrat blancos 76 px en `y` 1330 (las tarjetas van arriba), sin píldora: el destacado en serif
  itálica blanca (`emphBox` null, `emphItalic` true, `emphCase` asis). `autoZoom` false, sin íconos ni sonidos.
- `estilo_c.json` en el proyecto + `python3 clientes/herramientas/estilo_c.py <proyecto>` después de cada `build.py`.
  Banner azul con la pregunta al principio (`y` 960; sacar de `captions.json` los subtítulos que repite),
  etiqueta de sección arriba a la derecha (`y` 236, no toca la cabeza en plano abierto), pasos numerados en `y`
  860-1120 cuando enumera (cosas que dice él, 1-4 palabras).
- Video horizontal 4K (3840x2160): zoom 1.15 (cx 0.47, cy 0.40) y 1.3 (cx 0.47, cy 0.36) alternados: el recorte
  pegado arriba deja la cabeza más abajo y hay lugar para la etiqueta.
- **Nada encima de Sean** (feedback dic. 2026): la etiqueta compacta en `y` 220 tiene que quedar por ARRIBA de la
  cabeza con aire, en todos los planos; los pasos numerados debajo del mentón (`y` 985 en adelante). Confirmar
  en capturas de cada encuadre.

## Las preguntas de la entrevista NO se escuchan
Las preguntas que hace la persona detrás de cámara (o que Sean repite al principio) son solo referencia: nunca van
en el audio. El reel arranca en la respuesta de Sean (o en la parte de la pregunta que él mismo dice como gancho, si
la persona lo pide). La pregunta puede ir escrita en pantalla (banner o gancho).

## Stories animadas (preferidas, dic. 2026)
- La persona NO quiere stories de solo texto: siempre con video o fotos de Sean, animadas (MP4 1080x1920),
  como las de Vitalogy y K2. **Si Sean aparece hablando, se tiene que escuchar** (con subtítulos): nunca usar video
  de Sean hablando sin su audio; para stories mudas usar sus fotos. Sacar el audio de sus respuestas grabadas sobre
  el tema (carpeta de Drive del cliente), nunca de charlas de detrás de cámara. Fuente: carpeta de Drive del cliente (fotos profesionales en el despacho, b-roll de
  Sean en su escritorio, el cartel de la oficina). No usar fotos o videos donde se vean clientes u otras personas.
- Técnica: videos recortados a 1080x1920 en H.264 con `-g 1` (cada cuadro es clave, el seek es exacto), página con
  GSAP y `window.seek` asíncrono que sincroniza los `<video>`; un `render.js` propio que espera el seek en cada cuadro.
- Look: Sean en video arriba, degradé azul marino abajo con el título serif (Cormorant) y gráficos que explican
  (calendario, tarjetas, checklist, barra de edades, sello), pie con logo blanco y "Free consultation · (770) 415-8500".

- En el b-roll de detrás de cámara Sean dijo que no quiere promocionar "free consultations" para reunirse con él:
  en las stories el pie dice "(770) 415-8500 · seanwhitworth.com" (confirmar con la persona antes de volver a poner
  "Free consultation").

## Stories gráficas (PNG)
- Look: crema `#F7F4EE` + azul marino `#00287F`, títulos Cormorant Garamond 600 con itálica `#3C5FB0`, texto
  Montserrat, números en DM Serif Display (los números de Cormorant salen "old-style" y se ven desparejos).
  Pie azul con el logo blanco, "Free consultation · (770) 415-8500" y "General information only, not legal advice."
- Contenido: solo lo que dice su blog (seanwhitworth.com/blog), sin precios.
- Dic. 2026 (del blog): custodia (mamás no tienen ventaja, legal vs. physical, preferencia del hijo 14+ / 11-13),
  custodia en las fiestas en Cobb (plan de crianza, Navidad cae viernes, "winter break", cambios por escrito),
  preguntas para elegir abogado.

## Videos de YouTube (horizontal 1920x1080)
- Material: sus respuestas grabadas con 2 cámaras (frontal 4K horizontal + lateral 4K **vertical**, rotada -90 en
  los metadatos). Sincronizar por audio (en "Children - Can I change the parenting schedule later" la lateral va 0,62 s
  antes). Audio siempre de la cámara frontal.
- Planos: frontal abierto, frontal cerrado (Sean a la izquierda, tarjeta de la pregunta a la derecha) y lateral
  recortada a 16:9; nunca el mismo plano en dos tomas seguidas. Se cortan "uh/um", repeticiones y la voz de la entrevistadora.
- Gráfica: intro de 4 s con su foto, tarjeta azul por pregunta, chip del capítulo arriba a la izquierda, ideas clave
  arriba a la derecha, subtítulos abajo con destacados en píldora azul, logo de agua, cierre con teléfono y web.
  Entregar también el .srt y los capítulos para la descripción. Audio a -14 LUFS.
- Cuando Sean pide repetir una respuesta (p. ej. por el tema de abuso en "Can I refuse visitation"), usar la toma
  nueva, nunca la que él descartó.
