# Ziguu · web

Landing de Ziguu. Es un sitio estático: un `index.html` y la carpeta `img/`. No necesita build ni dependencias.

## Publicar

Subí la carpeta tal cual a cualquier hosting estático (Nginx, Apache, Netlify, Vercel, Cloudflare Pages, S3, etc.) con `index.html` en la raíz. Todas las rutas internas son relativas, así que funciona en la raíz del dominio o en una subcarpeta.

Para verla en local: `python3 -m http.server` y abrir http://localhost:8000.

## Dominio, medición y SEO

- Acceso de clientes: el botón "Ingresar" (nav de `index.html`) y "¿Ya tenés cuenta? Ingresá" (`registro.html`) apuntan a `https://app.ziguu.com/`. Si el login de la app queda en otra URL, cambiala en esos dos lugares.

- URL final: `https://ziguu.com/`. `og:url`, `og:image` y `<link rel="canonical">` ya apuntan ahí (la imagen OG tiene que ser URL absoluta para que WhatsApp/LinkedIn la muestren).
- Indexación: `index.html` y `registro.html` se indexan; `bases.html` sigue con `noindex` mientras sea borrador.
- `robots.txt` y `sitemap.xml` en la raíz (URLs absolutas a ziguu.com). Cuando se agregue una página pública, sumala al sitemap.
- Google Analytics 4: propiedad "Ziguu web", ID de medición `G-6KY134D99F`, en el `<head>` de cada página. Toda página nueva lleva el mismo bloque. `registro.html` manda el evento `sign_up` (con `rol`, sin datos personales) cuando la cuenta se crea.
- Search Console: propiedad de dominio `ziguu.com`, se verifica con un registro TXT en el DNS (Route 53), no con meta tag. Después de verificar, enviar `https://ziguu.com/sitemap.xml`.

Ya incluye favicon (`img/favicon.png`, `img/apple-touch-icon.png`), meta description e imagen para compartir (`img/og-image.jpg`, 1200×630). Mantenelos siempre.

## Notas

- Las fuentes (Space Grotesk, Inter, JetBrains Mono) se cargan desde Google Fonts.
- Versión actual publicada en https://web.temacy.com/ziguu/ (repo `SoyMatiLucero/temacy-webs`, carpeta `ziguu/`).

## Correos transaccionales

Las plantillas de correo de la app están en `emails/` (ver `emails/README.md`). No forman parte de la landing: si subís la carpeta al hosting, podés excluir `emails/`.

## Registro (`registro.html`) y Bases y condiciones (`bases.html`)

`registro.html` es el formulario de alta para compradores y proveedores. Es estático: valida en el navegador y hace `POST` a la app, que crea la cuenta y devuelve la URL de entrada (autologin). Propuesta completa y decisiones: [`docs/registro-propuesta.md`](docs/registro-propuesta.md). Bases: [`docs/bases-y-condiciones-v1.md`](docs/bases-y-condiciones-v1.md) (borrador, falta revisión legal; `bases.html` lo muestra con un aviso de borrador).

### Configurar

Arriba de `registro.html`, en `window.ZIGUU_REGISTRO`:

- `ENDPOINT`: URL del endpoint de la app (por ejemplo `https://app.ziguu.com/api/registro`). Vacío = **modo prueba**: valida todo y muestra lo que se enviaría, sin crear nada.
- `TURNSTILE_SITEKEY`: hoy tiene la clave de **prueba** pública de Cloudflare (`1x00000000000000000000AA`, siempre pasa). Para producción, crear el widget en Cloudflare Turnstile y poner la site key real. El secret va solo en el servidor.
- `BASES_URL` y `BASES_VERSION`: link y versión de las Bases que acepta el usuario.

Links útiles: `registro.html?rol=proveedor` abre en la pestaña de proveedor; `registro.html?codigo=K7M2Q9` precarga un código de invitación. También toma `utm_source` y `utm_campaign`.

### Lo que tiene que hacer la app (`POST ENDPOINT`)

Recibe JSON:

```json
{
  "rol": "comprador | proveedor",
  "nombre": "Ignacio Pérez",
  "email": "ignacio@empresa.com",
  "whatsapp": "+54 9 351 555 1234",
  "empresa": "Grupo Canter",
  "cuit": "30712345678",
  "rubros": ["Corralón", "Hierro y acero"],
  "password": "********",
  "codigo": "K7M2Q9",
  "acepta_bases": true,
  "bases_version": "v1-borrador",
  "turnstile_token": "…",
  "sitio_web": "",
  "ms_en_formulario": 41250,
  "origen": { "utm_source": "", "utm_campaign": "", "referrer": "" }
}
```

En este orden:

1. Validar `turnstile_token` contra `https://challenges.cloudflare.com/turnstile/v0/siteverify` con el secret. Si falla, 400.
2. Rechazar si `sitio_web` no viene vacío (honeypot) o `ms_en_formulario` < 3000.
3. Límite: 5 registros por hora por IP. Bloquear dominios de email descartables.
4. Validar de nuevo todo en el servidor (CUIT con dígito verificador, contraseña ≥ 8 y no de las más comunes, rubros si es proveedor).
5. Si el email ya tiene cuenta: responder igual que un alta nueva y mandar por mail un link para entrar (no revelar que existe).
6. Si el CUIT ya existe: no crear empresa. Si tiene usuarios, pedido de acceso al admin. Si es un proveedor precargado por un comprador y sin dueño, el usuario reclama ese perfil.
7. Crear empresa + usuario en nivel `inicial`, guardar `bases_version` y fecha de aceptación, origen y código. Mandar el mail `verificar-email` (en `emails/`).
8. Responder `200 {"redirect": "https://app.ziguu.com/entrar?t=<token de un solo uso, 60 s>"}`. La app canjea el token, crea la sesión (cookie `HttpOnly`, `Secure`, `SameSite=Lax`) y lleva a `/inicio`.

Errores: `4xx {"mensaje": "texto para mostrar al usuario"}`. Si el formulario y la app están en dominios distintos, habilitar CORS para el dominio de la web.

Niveles de cuenta: `inicial` (solo modo inicial, no escribe a terceros) → `verificada` (email verificado; tope 1 pedido por día a 5 proveedores) → `completa` (con código de invitación válido, o aprobada por el equipo Ziguu).
