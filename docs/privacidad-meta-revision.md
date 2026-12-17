# Política específica de Ziguu Soft para Meta

Fecha de revisión: 17/12/2026.
Página: privacidad-meta.html.
Destino: https://ziguu.com/privacidad-meta.html

## Confirmaciones del titular antes de publicar

- Nombre comercial Ziguu Soft; titular Maximiliano Solimo, actividad unipersonal en Argentina.
- El titular confirmó expresamente: República de Siria 641, CP 5000, Córdoba Capital,
  provincia de Córdoba, Argentina. No se trasladó el domicilio de otra sociedad por suposición.
- info@ziguu.com figura en el sitio y el repositorio. El titular confirmó que se monitorea
  y que las solicitudes de acceso, rectificación y supresión se atienden manualmente.
- El titular confirmó que no existe un plazo automático uniforme de borrado para mensajes,
  archivos y respaldos y que intervienen Meta y proveedores configurados para cada servicio,
  con posible tratamiento fuera de Argentina.
- Autorizó subir al repositorio y desplegar una vez lista. Después de esas confirmaciones
  se retiraron el aviso de borrador y los marcadores. No se atribuye aprobación de la app
  como Tech Provider ni se inventan contratos firmados, certificaciones, plazos fijos o
  purgas automáticas. La verificación del negocio no equivale a aprobar la aplicación.

## Archivos del cambio

- Nuevo privacidad-meta.html: 15 secciones, identidad de Ziguu Soft, canal manual de derechos,
  índice accesible, estilos del sitio y metadatos SEO/JSON-LD.
- Nuevo docs/privacidad-meta-revision.md: confirmaciones, límites y despliegue.
- sitemap.xml: una entrada nueva; conserva las anteriores.

No se modifica la política existente, la identidad fiscal de otras páginas, APIs, bases
de datos, funcionalidades ni Meta. Mientras se trabajaba, el PR #14 de main (5447473)
retiró bases.html y sus enlaces. Este cambio se actualizó a ese main: no borra ni
reintroduce el archivo ni enlaza el documento retirado.

## Evidencia técnica

- HTTPS del sitio y aplicación; autenticación, permisos, separación por organización
  y contraseñas con hash: comprobados por HTTPS y lectura del código existente.
- El webhook admite números, identificadores, estados, respuestas y archivos según las
  funciones habilitadas. El registro saliente conserva teléfono, wamid, emisor, plantilla,
  estado y fechas. No se afirma acceso a toda la agenda ni archivo completo de chats.
- Esta página no añade GA ni píxeles. La home existente conserva GA4. Se mantienen Inter
  y Space Grotesk desde Google Fonts y se informa esa conexión.
- Se describe atención manual por correo, no un callback de eliminación ni un portal
  automático. Los plazos de diez días corridos y cinco días hábiles son legales, no un SLA.
- La página tiene CSS móvil, salto al contenido, foco visible, encabezados semánticos,
  índice nativo y contenido legible sin ejecutar JavaScript.
- Computer Use detuvo la revisión en Firefox porque ese navegador no admite la aplicación
  de su política de URLs. No se usó otro automatizador para eludirla. No se afirma una
  comprobación visual móvil real.

## Información operativa a mantener documentada

La confirmación general del titular no acredita documentos no revisados. Siguen pendientes
de documentación interna y asesoramiento jurídico, sin atribuirlos como implementados:

1. Inventario por servicio de proveedores efectivos, datos recibidos, países y subencargados.
2. Acuerdos y mecanismos de transferencia internacional aplicables a cada proveedor:
   no se verificó la firma de cláusulas específicas y el texto no la afirma.
3. Calendario detallado de conservación por categoría y tratamiento de respaldos;
   no inventar plazos para completar esa documentación.
4. Trazabilidad de solicitudes y seguimiento de las obligaciones legales.
5. Coherencia de cada contrato y servicio con su responsable. La página específica
   no sustituye documentos que identifiquen a otra persona.

La publicación no certifica por sí misma cumplimiento integral ni garantiza aprobación de Meta.

## Fuentes oficiales consultadas

- Ley 25.326 actualizada:
  https://www.argentina.gob.ar/normativa/nacional/64790/actualizacion
- Decreto 1558/2001:
  https://www.argentina.gob.ar/normativa/nacional/70368/actualizacion
- AAIP, derechos y plazos:
  https://www.argentina.gob.ar/aaip/politica-de-privacidad-de-la-aaip
- AAIP, actualización de cláusulas para transferencias (27/11/2026):
  https://www.argentina.gob.ar/node/522723
  La Resolución 188/2026 se suma a los modelos de 2023; citarla no acredita su firma.
- WhatsApp Business Messaging Policy:
  https://business.whatsapp.com/policy
- WhatsApp Business Data Processing Terms:
  https://www.whatsapp.com/legal/business-data-processing-terms
- Meta, solicitudes de eliminación:
  https://developers.facebook.com/documentation/development/create-an-app/app-dashboard/data-deletion-callback

## Despliegue controlado

El sitio es estático: no requiere npm, Angular ni compilación. El vhost actual de ziguu.com
sirve /home/ubuntu/apps/ziguu-web y admite la nueva URL .html sin cambios de Nginx ni
reinicios de API. GitHub API devolvió cero workflows y runs en ziguu-web al revisarlo:
no se debe inventar ni disparar una Action de otro proyecto.

1. Validar HTML, enlaces, metadatos y ausencia de marcadores pendientes.
2. Subir a maxisolimo-prog/ziguu-web mediante la rama legal/privacidad-meta y llevar
   únicamente estos archivos a main, conservando los cambios ajenos.
3. Respaldar el sitemap del hosting. Instalar sólo privacidad-meta.html y su entrada
   nueva en sitemap.xml, mediante temporales y rename en el mismo directorio.
4. Forzar 0644 después de crear cada temporal, aun con umask restrictiva. No modificar
   secretos, las otras páginas ni sus permisos. El directorio público ya existe.
5. Verificar anónimamente HTTPS válido, 200, text/html, URL final exacta, cuerpo y recursos.
   No dar por publicado un archivo por el solo hecho de existir localmente o en GitHub.
6. Confirmar que /privacidad/ conserva su cuerpo y que las aplicaciones siguen sanas,
   sin modificarlas ni reiniciarlas. No modificar Meta.
7. Para revertir, retirar sólo la página nueva y su entrada de sitemap, o restaurar
   el respaldo correspondiente; nunca sustituir la política anterior.

Comprobación inicial: home HTTPS 200, política anterior 200 y /privacidad.html redirige
a /privacidad/; la nueva URL inicialmente devolvía 404. Registrar el 200 final tras desplegar.

## Publicacion verificada

El 17/12/2026 se instalo solamente privacidad-meta.html y se agrego su URL al sitemap del hosting.
La peticion HTTPS anonima devolvio 200, text/html y el cuerpo exacto del archivo del repositorio.
Se comparo la politica anterior antes/despues y su contenido no cambio; tampoco cambio index.html.
No se modificaron Meta, APIs o bases de datos ni se reiniciaron servicios. El cambio esta en
la rama legal/privacidad-meta del repositorio indicado.
