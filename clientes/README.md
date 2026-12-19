# Perfiles de clientes

Cada carpeta es un perfil independiente de `/editar-reel` (branding y reglas). **Solo branding**: los clips y los
renders de los clientes nunca se suben al repo (ver `.gitignore`).

Para usar un perfil en una sesión: `bash clientes/usar.sh <cliente>` (copia su `config.json` a la skill y crea sus
carpetas de clips y proyectos). Claude además lee `perfil.md` y aplica `reel-defaults.json` en cada `reel.json`.

| Carpeta | Cliente |
|---|---|
| `sean-whitworth` | The Law Offices of Sean R. Whitworth (Divorce and Family Law, Marietta GA) |
| `vitalogy-wellness` | Vitalogy Wellness & Med-Spa (med spa y medicina funcional, Homewood AL): videos estilo C y piezas estáticas PNG |
| `k2-restorative` | K2 Restorative Medicine & Med Spa (med spa, Birmingham AL): stories animadas de promos |
| `appfg-mendoza` | APPFG Mendoza (asociación de psicoanálisis vincular, Mendoza): posts, carruseles, historias y flyers editoriales |
| `curva-c-pilates` | Curva C Pilates Studio (estudio de Pilates reformer, Maipú, Mendoza): reels de humor/POV, historias y posts |
| `estilos/` | Estilos de edición generales sin branding (estilo C "Editorial cards") |
| `infinity-med-spa` | Infinity Med Spa of Georgia (boutique med spa, Douglasville GA): reels; perfil completo en el repo social-media-design |
