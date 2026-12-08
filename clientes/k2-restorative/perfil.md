# Perfil: K2 Restorative Medicine & Med Spa (`k2-restorative`)

Perfil independiente. No mezclar con Vitalogy Wellness & Med-Spa, Infinity Med Spa, Sean Whitworth ni ningún otro
cliente: ni colores, ni tipografías, ni logos, ni promos, ni equipo.

Prioridad de fuentes (de mayor a menor): instrucciones más recientes de la persona o del cliente > flyers y diseños
aprobados > web oficial (k2medicine.com) > mi interpretación.

- **[PERMANENTE]** reglas de marca que no vencen.
- **[TEMPORAL]** promos con fecha. Revisar antes de cada pieza.

Activar: `bash clientes/usar.sh k2-restorative` y aplicar `reel-defaults.json` en cada `reel.json` (videos).

---

## 1. Brand Guidelines [PERMANENTE]

### Datos del negocio (del flyer oficial del 8 dic 2026)
| Campo | Dato |
|---|---|
| Nombre | K2 Restorative Medicine & Med Spa |
| Dirección | 3536 Vann Road, Birmingham, Alabama 35235 |
| Teléfono | 205-255-1232 ("Call … to Book or Prepay") |
| Web | K2MEDICINE.COM |
| Turnos | "Same-Day Appointments Based on Availability, or Prepay and Schedule Later." |
| Instagram | **Pendiente:** pedir el usuario a la persona |
| Idioma de las piezas | Inglés (EE. UU.) |

### Paleta (muestreada del flyer)
| Uso | Color |
|---|---|
| Berenjena (logo, títulos, píldoras) | `#3D3147` (texto `#42354F`) |
| Teal (precios, acentos, tarjeta principal) | `#3AA0A3` / `#48B0B3` (degradé `#55B9BB` → `#2E8C8F`) |
| Dorado (marco fino, divisores) | `#C0A789` |
| Champagne (resaltado sobre berenjena) | `#E7D4B6` |
| Fondo | crema / blanco cálido `#FBF8F3` |

No usar el plum/lavanda/lima de Vitalogy.

### Tipografías
- **Gráficas:** Playfair Display (OFL, Fontsource): Bold/Black para títulos y precios, Italic para bajadas.
  Cinzel 600/700 en mayúsculas espaciadas (0.06–0.32em) para eyebrows, fechas y etiquetas ("DAY 2 OF 12 DAYS…",
  "FACE", "NECK").
- **Videos (skill):** `dmserif` como serif (no hay Playfair en la skill) y `montserrat-b` para el texto corrido.

### Logo
- `assets/logo-desde-flyer.png`: recortado del flyer, transparente y en berenjena. **Baja resolución** (420 px):
  usarlo chico. Para fondos oscuros o teal, invertirlo a blanco (`filter: brightness(0) invert(1)`).
- **Pendiente:** pedir el logo original (PNG/SVG) en alta, versión clara y oscura.

### Dirección de arte (según el flyer aprobado)
- Elegante y clásico: fondo crema con marco dorado fino redondeado y mucho aire.
- Fecha en píldora berenjena; precio grande en teal.
- Tarjetas tipo gift card (teal con "$600 FACE", crema con "FREE NECK") y cartel colgante "SAVE $…".
- Temporada: adornos navideños teal y dorados con bokeh en las esquinas, sin tapar el texto.

### Tono y copy
- Copy directo de promo: tratamiento, precio, ahorro, urgencia ("One Day Only"), teléfono y dirección.
- Usar el copy del cliente tal cual, por ejemplo "Tighter, Firmer, Younger-Looking Skin". No inventar beneficios
  nuevos.

## 2. Reglas médicas y de marketing [PERMANENTE]
- Nunca inventar precios, ofertas, fechas, links, códigos ni condiciones. Solo lo que da la persona o el cliente.
- Sin testimonios, before/afters ni estadísticas sin una fuente del cliente y sin autorización.
- Sin promesas de resultados garantizados. Si hay before/afters: "Results may vary."
- Nombres de marcas de tratamientos tal como los escribe el cliente ("Virtue RF").

## 3. Plataformas
- Stories 1080x1920: dejar libres arriba 250 px y abajo ~170 px (barra de respuesta). El pie con teléfono,
  dirección y web debe terminar antes de y=1760.
- Stories animadas en MP4 (pedido de la persona). Ver la sección 5.

## 4. Promociones [TEMPORAL]
| Promo | Fecha | Detalle (del flyer) | Estado |
|---|---|---|---|
| 12 Days of Christmas — Day 2 | Martes 8 dic 2026, un solo día | Virtue RF Face and Neck: Only $600, plus "We'll Treat Your Neck FREE", SAVE $199 | Vence 8 dic 2026 |
| 12 Days of Christmas — demás días | Dic 2026 | **Pendiente:** la persona va mandando un flyer por día | — |

## 5. Historial de contenido y diseños aprobados
- **2026-12-08, story animada "Day 2 Virtue RF Face & Neck"** (MP4, 10 s): adaptación del flyer a 1080x1920 con
  animación GSAP.
  - Animación:
    - se dibuja el marco dorado;
    - entran los adornos y el bokeh;
    - el eyebrow aparece letra por letra;
    - la píldora de la fecha se abre con un brillo;
    - el tagline va palabra por palabra;
    - el divisor se dibuja con un copo;
    - el precio gira como una tragamonedas hasta $600;
    - las tarjetas entran volando;
    - el cartel "SAVE" se balancea;
    - un sello teal "TODAY · ONE DAY ONLY" gira;
    - aparece el pie.
  - Fuente: `~/reel-edits/k2-restorative/disenos/2026-12-08-day2-virtue-rf/v1/story.html` (local).
    Render: `clientes/herramientas/render_stories_video.js`.
  - Truco de la tragamonedas: Playfair usa números old-style, que bajan de la línea; dejar un margen entre los
    dígitos de la tira para que no asomen.

## 6. Feedback de la persona
| Fecha | Nota |
|---|---|
| 2026-12-08 | "No quiero una story estática": las stories van animadas. |
| 2026-12-08 | La v1 era lenta ("aparecen los elementos muy de a poco"). Todo tiene que estar en pantalla a los ~6.5 s; story de ~10 s. Ritmo de entradas: ~1.65× más rápido que la v1. |

## 7. Pendientes para pedir
- Usuario de Instagram, logo original en alta, web y redes para verificar servicios.
- Flyers de los otros días de los "12 Days of Christmas".
- Equipo, servicios y restricciones del cliente (como en el perfil de Vitalogy).
