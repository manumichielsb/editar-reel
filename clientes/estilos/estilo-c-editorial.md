# Estilo C: "Editorial cards" (stories y reels)

Estilo general, sin branding de ningún cliente. Cada cliente lo aplica con SUS colores y fuentes
(ver `clientes/<cliente>/perfil.md`). Sacado de 3 ejemplos de referencia (tratamiento paso a paso, promo con
pasos, tutorial grabando pantalla). Los videos de referencia NO van al repo.

## La idea
El video es crudo (celular en mano, sin zooms ni efectos) y todo el diseño lo hacen las tarjetas y la tipografía.
Look de revista: crema + un color oscuro de marca + un dorado/acento fino. Calmo, premium, cero ruido.

## 1. Subtítulos "mixed type" (la firma del estilo)
- 1 a 4 palabras por vez, centrados, en la mitad inferior (y ~1150-1350 en 1080x1920), aparecen palabra por palabra.
- Palabras normales: sans geométrica grande, peso medium/semibold, tracking negativo (-2 a -3 %), blanco,
  con un glow/sombra suave (no contorno, no caja).
- La palabra clave: la MISMA línea pero en serif condensada itálica (tipo Instrument Serif / Playfair italic),
  más alta (~1.25x), blanca. Nada de color ni píldora: el contraste es solo de tipografía.
- Una clave cada 1-2 frases (el nombre del tratamiento, el verbo del paso, el número, el beneficio).

## 2. Tarjeta-etiqueta de sección (arriba a la derecha)
- Rectángulo crema (#F6F1E9 aprox. o el claro de la marca), radio ~22 px, borde fino 2 px del acento, sombra suave.
- Línea 1: ✦ + eyebrow en versalitas con mucho espaciado (STEP 01, THE TREATMENT, IN OFFICE, AT HOME), acento.
- Línea 2: título en serif (Lora / Newsreader), oscuro, ~56 px.
- Línea 3 (opcional): bajada en sans chica gris.
- Queda fija toda la sección y se reemplaza en el próximo paso (entra con fade + 12 px hacia arriba).

## 3. Chips de beneficios
- Píldoras crema con ✦ + texto en serif itálica, alineadas a la derecha, se apilan de a una (~0.5 s entre cada una).
- 3-4 máximo ("No needles / Pain-free / ..."). Ideal para el cierre de un tratamiento.

## 4. Tarjetas de pasos numerados
- Rectángulo crema ancho (~80 % del ancho), círculo del color oscuro de marca con número en serif claro,
  título sans bold oscuro + bajada sans gris.
- Se apilan 1, 2, 3 a medida que se nombran; si hay más de 3, se limpia y siguen 4, 5, 6.

## 5. Banner principal / cierre
- Tarjeta del color oscuro de marca con borde del acento: eyebrow espaciado claro arriba, frase grande en serif
  itálica con UNA palabra en el acento, y opcional una píldora del acento con texto en mayúsculas espaciadas.
- Al principio (el gancho: "How to get your ...") y al final (cierre cálido tipo "We can't wait to see you").
  El cierre es opcional, como siempre.

## 6. Versión tutorial / grabación de pantalla (stories)
- Tarjeta crema fija arriba con el nombre del evento/tema y la fecha en versalitas.
- Una tarjeta de paso numerada por acción que se ve en pantalla, cerca de donde ocurre (sin tapar lo que se toca).
- Tapar datos personales que aparezcan (teléfonos, mails) como siempre.

## Ritmo y sonido
- Pocos cortes; se deja respirar el plano. Sin zoom automático, sin flashes, sin íconos animados, sin SFX
  (como mucho un "pop" muy bajo al entrar cada tarjeta, si el cliente quiere).
- Música suave opcional por debajo de la voz.

## Implementación con la skill
- `reel.json`: `autoZoom: false`, `sfx.gain` 0 (o muy bajo), captions sin `emphBox`, sin color de énfasis.
- Las tarjetas y la tipografía mixta van como HTML/CSS propio inyectado después del build (como `quote_font.py`):
  `clientes/herramientas/estilo_c.py` (se arma con el primer video real y se reusa para todos los clientes).
- Zona segura: las tarjetas de arriba desde y 230; nada debajo de y 1470.
